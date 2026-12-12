"""Appearance-mode and .hpf theme persistence tests."""

import json

import pytest

from hfe_theme import normalize_appearance_mode, stored_appearance_mode
from hfe_project import PROJECT_FORMAT, PROJECT_VERSION, ProjectError, create_project, load_project


def test_normalize_appearance_mode_accepts_case_insensitive_values():
    assert normalize_appearance_mode("System") == "system"
    assert normalize_appearance_mode("LIGHT") == "light"
    assert normalize_appearance_mode("Dark") == "dark"


def test_invalid_appearance_mode_uses_safe_fallback():
    assert normalize_appearance_mode("automatic", "light") == "light"
    assert normalize_appearance_mode("", "unknown") == "system"
    assert normalize_appearance_mode(None) == "system"


def test_stored_appearance_mode_handles_missing_or_malformed_settings():
    assert stored_appearance_mode({"appearance_mode": "dark"}) == "dark"
    assert stored_appearance_mode({}) == "system"
    assert stored_appearance_mode(None, "light") == "light"


def test_project_theme_is_saved_and_reloaded(tmp_path):
    project = create_project(tmp_path, "Theme Project")
    project.save({"appearance_mode": "dark"})

    reopened = load_project(project.project_file)
    assert stored_appearance_mode(reopened.resolve_settings()) == "dark"
    raw = json.loads(project.project_file.read_text(encoding="utf-8"))
    assert raw["settings"]["appearance_mode"] == "dark"


@pytest.mark.parametrize("mode", ["auto", "midnight", "LIGHTER", ""] )
def test_project_rejects_unknown_appearance_mode(tmp_path, mode):
    project = create_project(tmp_path, "Invalid Theme")
    document = json.loads(project.project_file.read_text(encoding="utf-8"))
    document["settings"]["appearance_mode"] = mode
    project.project_file.write_text(json.dumps(document), encoding="utf-8")
    with pytest.raises(ProjectError, match="appearance mode"):
        load_project(project.project_file)
