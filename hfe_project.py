"""Henkan FE project-file support (.hpf).

The project format is intentionally plain JSON so it can be inspected and migrated
without a proprietary serializer. Paths inside a project are stored relatively.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, Mapping

PROJECT_EXTENSION = ".hpf"
PROJECT_FORMAT = "HenkanFEProject"
PROJECT_VERSION = 1


class ProjectError(ValueError):
    """Raised when a Henkan FE project cannot be created, read, or saved."""


def safe_project_name(name: str) -> str:
    """Return a Windows-safe single folder name, rejecting empty/dot names."""
    value = str(name or "").strip()
    value = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", value)
    value = value.rstrip(" .")
    if not value or value in {".", ".."}:
        raise ProjectError("Enter a project name containing at least one valid character.")
    device_names = {"CON", "PRN", "AUX", "NUL", *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}
    if value.split(".", 1)[0].upper() in device_names:
        value = "_" + value
    return value[:120]


def default_projects_directory(home: str | os.PathLike | None = None) -> Path:
    """Return the standard per-user project directory."""
    base = Path(home).expanduser() if home is not None else Path.home()
    return base / "Documents" / "Henkan FE Projects"


class HFEProject:
    """A loaded Henkan FE project and its resource directory."""

    def __init__(self, project_file: str | os.PathLike, data: dict[str, Any]):
        self.project_file = Path(project_file).resolve()
        self.root = self.project_file.parent
        self.data = data

    @property
    def name(self) -> str:
        return str(self.data.get("project_name") or self.root.name)

    @property
    def resources_dir(self) -> Path:
        return self.root / "resources"

    @property
    def output_dir(self) -> Path:
        return self.root / "output"

    @property
    def cache_dir(self) -> Path:
        return self.root / "cache"

    @property
    def settings(self) -> dict[str, Any]:
        settings = self.data.get("settings", {})
        return dict(settings) if isinstance(settings, dict) else {}

    def save(self, settings: Mapping[str, Any] | None = None) -> None:
        if settings is not None:
            self.data["settings"] = _make_paths_relative(dict(settings), self.root)
        self.data["updated_at"] = _now()
        _atomic_json_write(self.project_file, self.data)

    def resolve_settings(self) -> dict[str, Any]:
        return _resolve_relative_paths(self.settings, self.root)

    def import_resource(self, key: str, source: str | os.PathLike, category: str | None = None) -> str:
        """Copy a source file/folder into resources and return its project-local path.

        A source already inside this project is kept in place. Resource names are
        collision-safe, and an existing resource for the same key is reused when
        it points at the same source.
        """
        source_path = Path(source).expanduser().resolve()
        if not source_path.exists():
            raise ProjectError(f"Resource does not exist: {source_path}")
        if not (source_path.is_file() or source_path.is_dir()):
            raise ProjectError(f"Resource must be a file or folder: {source_path}")

        try:
            relative = source_path.relative_to(self.root)
            result = str(relative)
            self.data.setdefault("resources", {})[key] = result.replace(os.sep, "/")
            self.save()
            return str(source_path)
        except ValueError:
            pass

        resource_root = self.resources_dir / (category or _safe_component(key))
        resource_root.mkdir(parents=True, exist_ok=True)
        name = source_path.name or _safe_component(key)
        target = resource_root / name
        record = self.data.setdefault("resources", {}).get(key)
        if record:
            previous = (self.root / record).resolve()
            if previous.exists() and previous.name == name:
                target = previous

        if target.exists():
            # A path already registered for this resource key is the project's
            # previous copy: refresh it from the newly selected source. An
            # unrelated same-name resource is never overwritten.
            is_registered_target = bool(record and (self.root / record).resolve() == target.resolve())
            if is_registered_target and source_path.is_dir() == target.is_dir():
                if target.is_dir():
                    shutil.rmtree(target)
                else:
                    target.unlink()
            else:
                target = _unique_path(target)

        if source_path.is_dir():
            shutil.copytree(source_path, target, symlinks=False)
        else:
            shutil.copy2(source_path, target)

        result = str(target.relative_to(self.root)).replace(os.sep, "/")
        self.data.setdefault("resources", {})[key] = result
        self.save()
        return str(target)


def create_project(parent_directory: str | os.PathLike, name: str) -> HFEProject:
    """Create ``parent/name/name.hpf`` plus project-local resources/output/cache."""
    clean_name = safe_project_name(name)
    parent = Path(parent_directory).expanduser().resolve()
    root = parent / clean_name
    project_file = root / (clean_name + PROJECT_EXTENSION)
    if root.exists():
        raise ProjectError(f"A folder named '{clean_name}' already exists at {parent}.")

    # Claim the project directory atomically before creating children. If another
    # process creates it after the check above, never clean up or delete that folder.
    try:
        root.mkdir(parents=True, exist_ok=False)
    except FileExistsError as exc:
        raise ProjectError(f"A folder named '{clean_name}' already exists at {parent}.") from exc
    except OSError as exc:
        raise ProjectError(f"Could not create the project folder: {exc}") from exc

    try:
        (root / "resources").mkdir()
        for category in ("voicebanks", "dictionaries", "vqm", "v3v2", "built_db"):
            (root / "resources" / category).mkdir()
        (root / "output").mkdir()
        (root / "cache").mkdir()
        (root / "output" / "converted").mkdir()
        (root / "output" / "database").mkdir()
        (root / "output" / "packages").mkdir()
        (root / "output" / "v3v2").mkdir()
    except OSError as exc:
        shutil.rmtree(root, ignore_errors=True)
        raise ProjectError(f"Could not create the project folder: {exc}") from exc

    now = _now()
    data = {
        "format": PROJECT_FORMAT,
        "version": PROJECT_VERSION,
        "project_name": clean_name,
        "created_at": now,
        "updated_at": now,
        "resources": {},
        "settings": {},
    }
    project = HFEProject(project_file, data)
    try:
        project.save()
    except OSError as exc:
        shutil.rmtree(root, ignore_errors=True)
        raise ProjectError(f"Could not write the project file: {exc}") from exc
    return project


def load_project(project_file: str | os.PathLike) -> HFEProject:
    """Load and validate a .hpf project file."""
    path = Path(project_file).expanduser().resolve()
    if path.suffix.lower() != PROJECT_EXTENSION:
        raise ProjectError(f"Henkan FE project files must use the {PROJECT_EXTENSION} extension.")
    if not path.is_file():
        raise ProjectError(f"Project file not found: {path}")
    try:
        with path.open("r", encoding="utf-8") as stream:
            data = json.load(stream)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ProjectError(f"Could not read this project file: {exc}") from exc
    if not isinstance(data, dict) or data.get("format") != PROJECT_FORMAT:
        raise ProjectError("This is not a valid Henkan FE project file.")
    version = data.get("version")
    if isinstance(version, bool) or not isinstance(version, int) or version < 1:
        raise ProjectError("The project file has an invalid format version.")
    if version > PROJECT_VERSION:
        raise ProjectError(
            f"This project was created with a newer Henkan FE project format (version {version}). "
            f"This app supports version {PROJECT_VERSION}."
        )
    settings = data.get("settings", {})
    resources = data.get("resources", {})
    if not isinstance(settings, dict) or not isinstance(resources, dict):
        raise ProjectError("The project file is missing valid settings or resource metadata.")
    _validate_project_paths(settings, resources)
    appearance = settings.get("appearance_mode")
    if appearance is not None and str(appearance).strip().lower() not in ("system", "light", "dark"):
        raise ProjectError("The project contains an unsupported appearance mode. Use System, Light, or Dark.")
    return HFEProject(path, data)


def _validate_project_paths(settings: Mapping[str, Any], resources: Mapping[str, Any]) -> None:
    """Reject malformed or escaping project-relative paths before the GUI uses them."""
    for key, value in resources.items():
        if not isinstance(key, str) or not key.strip() or not isinstance(value, str) or not value.strip():
            raise ProjectError("The project file contains invalid resource metadata.")
        _validate_relative_path(value, f"resource '{key}'")

    path_keys = {"bank", "out", "dict", "db_path", "pkg_db", "pkg_out", "pkg_dest", "growl_wav"}

    def walk(value: Any, key: str | None = None) -> None:
        if isinstance(value, dict):
            for child_key, child_value in value.items():
                walk(child_value, child_key)
        elif isinstance(value, list):
            for child_value in value:
                walk(child_value, key)
        elif key in path_keys and isinstance(value, str) and value:
            normalized = value.replace("\\", "/")
            # Only the known project folders are interpreted as project-relative
            # paths. Other relative values remain legacy/application values.
            if normalized.startswith(("resources/", "output/", "cache/")):
                _validate_relative_path(normalized, f"setting '{key}'")

    walk(settings)


def _validate_relative_path(value: str, description: str) -> None:
    normalized = value.replace("\\", "/")
    posix = PurePosixPath(normalized)
    windows = PureWindowsPath(value)
    if (posix.is_absolute() or windows.is_absolute() or windows.drive or not posix.parts or
            any(part == ".." for part in posix.parts)):
        raise ProjectError(f"The project file contains an unsafe path for {description}.")


def _now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _safe_component(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_. -]+", "_", str(value)).strip(" .") or "resource"


def _unique_path(path: Path) -> Path:
    stem, suffix = path.stem, path.suffix
    parent = path.parent
    index = 2
    while True:
        candidate = parent / f"{stem}_{index}{suffix}"
        if not candidate.exists():
            return candidate
        index += 1


def _make_paths_relative(value: Any, root: Path, key: str | None = None) -> Any:
    path_keys = {"bank", "out", "dict", "db_path", "pkg_db", "pkg_out", "pkg_dest", "growl_wav"}
    if isinstance(value, dict):
        return {name: _make_paths_relative(item, root, name) for name, item in value.items()}
    if isinstance(value, list):
        return [_make_paths_relative(item, root, key) for item in value]
    if key in path_keys and isinstance(value, str) and os.path.isabs(value):
        try:
            return Path(value).resolve().relative_to(root).as_posix()
        except (ValueError, OSError):
            return value
    return value


def _resolve_relative_paths(value: Any, root: Path, key: str | None = None) -> Any:
    path_keys = {"bank", "out", "dict", "db_path", "pkg_db", "pkg_out", "pkg_dest", "growl_wav"}
    if isinstance(value, dict):
        return {name: _resolve_relative_paths(item, root, name) for name, item in value.items()}
    if isinstance(value, list):
        return [_resolve_relative_paths(item, root, key) for item in value]
    if key in path_keys and isinstance(value, str) and value and not os.path.isabs(value):
        if value.startswith(("resources/", "output/", "cache/")):
            return str((root / Path(value)).resolve())
    return value


def _atomic_json_write(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except OSError:
            pass
        raise
