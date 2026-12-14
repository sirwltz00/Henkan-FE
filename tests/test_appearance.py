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

def test_app_does_not_override_customtkinter_internal_appearance_method():
    """App must leave CTk._apply_appearance_mode intact during root construction."""
    import ast
    from pathlib import Path

    gui_path = Path(__file__).resolve().parents[1] / "gui.py"
    tree = ast.parse(gui_path.read_text(encoding="utf-8"))
    app_class = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef) and node.name == "App"
    )
    method_names = {
        node.name for node in app_class.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }

    # CustomTkinter calls this method inside CTk.__init__ before App.__init__
    # has created appearance_mode_var. Defining it on App shadows CTk's method.
    assert "_apply_appearance_mode" not in method_names
    assert "_set_appearance_preference" in method_names


def test_theme_preference_call_sites_are_application_wide():
    from pathlib import Path

    gui_source = (Path(__file__).resolve().parents[1] / "gui.py").read_text(encoding="utf-8")
    assert "reverse_appearance.get(mode_var.get(), 'System')" in gui_source
    assert "self._set_appearance_preference(project_mode" not in gui_source
    assert "self._apply_appearance_mode(" not in gui_source
    assert "Appearance, accent colour and UI language are application-wide preferences." in gui_source


def test_new_project_and_project_save_do_not_store_app_preferences():
    from pathlib import Path

    gui_source = (Path(__file__).resolve().parents[1] / "gui.py").read_text(encoding="utf-8")
    assert "appearance_mode" not in gui_source.split("def _save_project(self):", 1)[1].split("def _close(self):", 1)[0]
    new_project = gui_source.split("def _new_project_dialog(self):", 1)[1].split("def _open_project_dialog(self):", 1)[0]
    assert "appearance_mode" not in new_project
    assert "accent_color" not in new_project
    assert "language_var" not in new_project

