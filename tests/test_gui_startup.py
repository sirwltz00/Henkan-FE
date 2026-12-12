"""GUI entry-point smoke tests that do not require CustomTkinter or a display."""

import ast
from pathlib import Path
from types import SimpleNamespace


GUI_SOURCE = Path(__file__).resolve().parents[1] / "gui.py"


def _load_main(namespace):
    """Compile the real module-level main() without importing GUI dependencies."""
    tree = ast.parse(GUI_SOURCE.read_text(encoding="utf-8"), filename=str(GUI_SOURCE))
    main_node = next(
        node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "main"
    )
    isolated = ast.Module(body=[main_node], type_ignores=[])
    exec(compile(isolated, str(GUI_SOURCE), "exec"), namespace)
    return namespace["main"]


def test_main_initializes_theme_without_instance_self():
    calls = []

    class FakeApp:
        def __init__(self):
            calls.append("app-created")

        def mainloop(self):
            calls.append("mainloop")

    namespace = {
        "ctk": SimpleNamespace(
            set_appearance_mode=lambda mode: calls.append(("appearance", mode)),
            set_default_color_theme=lambda theme: calls.append(("theme", theme)),
        ),
        "sys": SimpleNamespace(platform="linux"),
        "App": FakeApp,
    }
    main = _load_main(namespace)

    main()

    assert calls == [
        ("appearance", "system"),
        ("theme", "blue"),
        "app-created",
        "mainloop",
    ]


def test_main_opens_requested_project_after_app_creation():
    calls = []

    class FakeApp:
        def after(self, delay, callback):
            calls.append(("after", delay))
            callback()

        def _open_project_path(self, path):
            calls.append(("open-project", path))

        def mainloop(self):
            calls.append("mainloop")

    namespace = {
        "ctk": SimpleNamespace(
            set_appearance_mode=lambda _mode: None,
            set_default_color_theme=lambda _theme: None,
        ),
        "sys": SimpleNamespace(platform="linux"),
        "App": FakeApp,
    }
    main = _load_main(namespace)

    main("/tmp/example.hpf")

    assert calls == [
        ("after", 100),
        ("open-project", "/tmp/example.hpf"),
        "mainloop",
    ]
