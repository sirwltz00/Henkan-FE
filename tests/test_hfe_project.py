import json
from pathlib import Path

import pytest

from hfe_project import (
    PROJECT_FORMAT, PROJECT_VERSION, ProjectError, create_project,
    load_project, safe_project_name,
)


def test_create_project_has_expected_layout_and_json_hpf(tmp_path):
    project = create_project(tmp_path, "Kanata's Project")

    assert project.project_file == tmp_path / "Kanata's Project" / "Kanata's Project.hpf"
    assert project.resources_dir.is_dir()
    for category in ("voicebanks", "dictionaries", "vqm", "v3v2", "built_db"):
        assert (project.resources_dir / category).is_dir()
    assert project.output_dir.is_dir()
    assert project.cache_dir.is_dir()
    assert (project.output_dir / "v3v2").is_dir()
    document = json.loads(project.project_file.read_text(encoding="utf-8"))
    assert document["format"] == PROJECT_FORMAT
    assert document["version"] == PROJECT_VERSION
    assert document["project_name"] == "Kanata's Project"


def test_project_settings_round_trip_and_internal_paths_are_relative(tmp_path):
    project = create_project(tmp_path, "Project")
    bank_path = project.resources_dir / "voicebanks" / "Bank"
    bank_path.mkdir(parents=True)
    output_path = project.output_dir / "converted"

    project.save({"bank": str(bank_path), "out": str(output_path), "db_name": "Singer"})
    reopened = load_project(project.project_file)
    values = reopened.resolve_settings()

    assert values["bank"] == str(bank_path)
    assert values["out"] == str(output_path)
    assert values["db_name"] == "Singer"
    raw = json.loads(project.project_file.read_text(encoding="utf-8"))
    assert raw["settings"]["bank"] == "resources/voicebanks/Bank"
    assert raw["settings"]["out"] == "output/converted"


def test_import_resource_copies_files_and_directories_into_resources(tmp_path):
    project = create_project(tmp_path / "projects", "Project")
    original_file = tmp_path / "dict.txt"
    original_file.write_text("dictionary", encoding="utf-8")
    original_folder = tmp_path / "Voicebank"
    original_folder.mkdir()
    (original_folder / "oto.ini").write_text("a.wav=a,0,0,0,0", encoding="utf-8")

    copied_file = Path(project.import_resource("dictionary", original_file, "dictionaries"))
    copied_folder = Path(project.import_resource("voicebank", original_folder, "voicebanks"))

    assert copied_file.read_text(encoding="utf-8") == "dictionary"
    assert (copied_folder / "oto.ini").is_file()
    assert copied_file.is_relative_to(project.resources_dir)
    assert copied_folder.is_relative_to(project.resources_dir)
    reopened = load_project(project.project_file)
    assert reopened.data["resources"]["dictionary"] == "resources/dictionaries/dict.txt"


def test_import_resource_rejects_missing_source(tmp_path):
    project = create_project(tmp_path, "Project")
    with pytest.raises(ProjectError, match="does not exist"):
        project.import_resource("missing", tmp_path / "nope.wav")


def test_load_rejects_invalid_or_newer_project_format(tmp_path):
    bad = tmp_path / "bad.hpf"
    bad.write_text('{"format":"not-Henkan"}', encoding="utf-8")
    with pytest.raises(ProjectError, match="not a valid"):
        load_project(bad)

    newer = tmp_path / "newer.hpf"
    newer.write_text(json.dumps({
        "format": PROJECT_FORMAT, "version": PROJECT_VERSION + 1,
        "resources": {}, "settings": {},
    }), encoding="utf-8")
    with pytest.raises(ProjectError, match="newer"):
        load_project(newer)


def test_project_name_is_safe_and_existing_project_is_not_overwritten(tmp_path):
    assert safe_project_name("  Hi: there.  ") == "Hi_ there"
    with pytest.raises(ProjectError):
        safe_project_name("..")
    assert safe_project_name("NUL.txt").startswith("_")
    create_project(tmp_path, "Same")
    with pytest.raises(ProjectError, match="already exists"):
        create_project(tmp_path, "Same")


def test_reimporting_same_resource_key_refreshes_the_project_copy(tmp_path):
    project = create_project(tmp_path / "projects", "Project")
    original = tmp_path / "Voicebank"
    original.mkdir()
    sample = original / "oto.ini"
    sample.write_text("old", encoding="utf-8")

    first = Path(project.import_resource("voicebank", original, "voicebanks"))
    sample.write_text("updated", encoding="utf-8")
    second = Path(project.import_resource("voicebank", original, "voicebanks"))

    assert second == first
    assert (second / "oto.ini").read_text(encoding="utf-8") == "updated"


def test_external_paths_remain_absolute_in_project_settings(tmp_path):
    project = create_project(tmp_path / "projects", "Project")
    external_output = tmp_path / "External Output"
    project.save({"out": str(external_output)})

    reopened = load_project(project.project_file)
    assert reopened.resolve_settings()["out"] == str(external_output)



def test_load_rejects_resource_paths_that_escape_the_project(tmp_path):
    path = tmp_path / "unsafe.hpf"
    path.write_text(json.dumps({
        "format": PROJECT_FORMAT,
        "version": PROJECT_VERSION,
        "resources": {"voicebank": "resources/../../outside"},
        "settings": {},
    }), encoding="utf-8")
    with pytest.raises(ProjectError, match="unsafe path"):
        load_project(path)


def test_load_rejects_absolute_resource_paths_and_escaping_project_settings(tmp_path):
    absolute = tmp_path / "absolute.hpf"
    absolute.write_text(json.dumps({
        "format": PROJECT_FORMAT,
        "version": PROJECT_VERSION,
        "resources": {"voicebank": "C:/outside/Voicebank"},
        "settings": {},
    }), encoding="utf-8")
    with pytest.raises(ProjectError, match="unsafe path"):
        load_project(absolute)

    escaping = tmp_path / "escaping.hpf"
    escaping.write_text(json.dumps({
        "format": PROJECT_FORMAT,
        "version": PROJECT_VERSION,
        "resources": {},
        "settings": {"bank": "resources/../../outside/Voicebank"},
    }), encoding="utf-8")
    with pytest.raises(ProjectError, match="unsafe path"):
        load_project(escaping)
