"""Tests for theme, accent, localization and bundled-font UI infrastructure."""
from pathlib import Path

from hfe_i18n import SUPPORTED_LANGUAGES, normalize_language, translate
from hfe_theme import ACCENT_PRESETS, DEFAULT_ACCENT, accent_hover_color, normalize_hex_color


def test_all_requested_interface_languages_are_available():
    assert set(SUPPORTED_LANGUAGES) == {"en", "ja", "id", "es", "zh"}
    for code in SUPPORTED_LANGUAGES:
        assert normalize_language(code) == code


def test_invalid_language_uses_english_fallback():
    assert normalize_language("xx") == "en"
    assert normalize_language("xx", "ja") == "ja"


def test_primary_settings_strings_are_translated_in_each_non_english_language():
    strings = ["Settings", "Appearance", "Accent color", "Language", "Apply", "Cancel",
               "Use color", "Custom color…", "Custom accent color",
               "Create Henkan FE Project", "Open Henkan FE Project"]
    for code in ("ja", "id", "es", "zh"):
        for source in strings:
            assert translate(source, code) != source, (code, source)


def test_unknown_technical_strings_fall_back_to_english():
    assert translate("New untranslated diagnostic", "ja") == "New untranslated diagnostic"


def test_accent_presets_are_distinct_valid_colors():
    assert len(ACCENT_PRESETS) >= 8
    values = list(ACCENT_PRESETS.values())
    assert len({value.upper() for value in values}) == len(values)
    assert all(normalize_hex_color(value) == value.upper() for value in values)
    assert normalize_hex_color("#abc") == "#AABBCC"
    assert normalize_hex_color("not-a-color") == DEFAULT_ACCENT


def test_hover_color_is_valid_and_darker():
    base = "#C0265E"
    hover = accent_hover_color(base)
    assert hover.startswith("#") and len(hover) == 7
    base_channels = [int(base[i:i + 2], 16) for i in (1, 3, 5)]
    hover_channels = [int(hover[i:i + 2], 16) for i in (1, 3, 5)]
    assert all(new <= old for old, new in zip(base_channels, hover_channels))


def test_windows_build_fetches_and_bundles_the_pinned_ui_font():
    root = Path(__file__).resolve().parents[1]
    workflow = (root / ".github" / "workflows" / "build.yml").read_text(encoding="utf-8")
    self_test = (root / "henkan_app.py").read_text(encoding="utf-8")
    fetcher = (root / "tools" / "fetch_ui_fonts.py").read_text(encoding="utf-8")
    assert "python tools/fetch_ui_fonts.py --required" in workflow
    assert '--add-data "$uiFonts;assets/fonts"' in workflow
    assert '"MPLUS1p-Regular.ttf"' in self_test
    assert '"MPLUS1p-Bold.ttf"' in self_test
    assert "git_blob_sha1" in fetcher
    assert (root / "assets" / "fonts" / "NOTICE.txt").is_file()


def test_settings_are_available_on_welcome_and_workspace_headers():
    root = Path(__file__).resolve().parents[1]
    source = (root / "gui.py").read_text(encoding="utf-8")
    assert "self.welcome_settings_button" in source
    header = source.split("def _header(self, parent):", 1)[1].split("def _field", 1)[0]
    assert "self._open_settings_dialog" in header
    settings_dialog = source.split("def _open_settings_dialog(self):", 1)[1].split("def _open_color_picker", 1)[0]
    assert "ACCENT_PRESETS.items()" in settings_dialog
    assert "SUPPORTED_LANGUAGES.values()" in settings_dialog
    assert "self._open_color_picker" in settings_dialog


def test_hsv_picker_supports_drag_and_rgb_hex_inputs():
    root = Path(__file__).resolve().parents[1]
    source = (root / "gui.py").read_text(encoding="utf-8")
    picker = source.split("def _open_color_picker(self, initial, on_apply):", 1)[1].split("def _open_appearance_dialog", 1)[0]
    assert "<B1-Motion>" in picker
    assert "def from_rgb" in picker
    assert "def from_hex" in picker
    assert "PhotoImage" in picker


def test_disabled_control_text_uses_theme_aware_muted_color_only_where_supported():
    root = Path(__file__).resolve().parents[1]
    source = (root / "gui.py").read_text(encoding="utf-8")
    checkbutton = source.split("class _CTkCheckbutton", 1)[1].split("class _CTkComboBox", 1)[0]
    combo = source.split("class _CTkComboBox", 1)[1].split("class _CTkSpinbox", 1)[0]
    option_menu = source.split("class _LocalizedCTkOptionMenu", 1)[1].split("class _LocalizedCTkCheckBox", 1)[0]
    entry = source.split("class _LocalizedCTkEntry", 1)[1].split("class _LocalizedCTkOptionMenu", 1)[0]
    assert "text_color_disabled" in checkbutton
    assert "text_color_disabled" in combo
    assert "text_color_disabled" in option_menu
    localized_checkbox = source.split("class _LocalizedCTkCheckBox", 1)[1]
    assert "text_color_disabled" in localized_checkbox
    assert "text_color_disabled" not in entry


def test_interface_does_not_override_the_bundled_font_with_system_specific_font_names():
    root = Path(__file__).resolve().parents[1]
    source = (root / "gui.py").read_text(encoding="utf-8")
    assert "M PLUS 1p" in source
    assert "Yu Gothic UI" not in source
    assert "Consolas" not in source
    assert "_bold_font(21)" in source


def test_direct_customtkinter_text_widgets_are_retranslatable_after_language_change():
    root = Path(__file__).resolve().parents[1]
    source = (root / "gui.py").read_text(encoding="utf-8")
    assert "ctk.CTkLabel(" not in source
    assert "ctk.CTkButton(" not in source
    assert "_LocalizedCTkLabel(" in source
    assert "_LocalizedCTkButton(" in source
    assert "_retranslate_widgets(self)" in source


def test_language_refresh_preserves_original_source_strings_for_repeated_switches():
    root = Path(__file__).resolve().parents[1]
    source = (root / "gui.py").read_text(encoding="utf-8")
    refresh = source.split("def _retranslate_widgets(self, root):", 1)[1].split("def _open_settings_dialog", 1)[0]
    assert "root._hfe_i18n_retranslating = True" in refresh
    assert "root.configure(text=tr(source))" in refresh
    assert "root._hfe_i18n_retranslating = False" in refresh
    # Configure wrappers must not replace the saved English lookup key during retranslation.
    assert source.count("if not getattr(self, '_hfe_i18n_retranslating', False):") >= 6


def test_sidebar_contains_v3v2_and_is_scrollable_on_short_windows():
    root = Path(__file__).resolve().parents[1]
    source = (root / "gui.py").read_text(encoding="utf-8")
    nav = source.split("class NavigationPages", 1)[1].split("class ScrollFrame", 1)[0]
    workspace = source.split("def _ui(self):", 1)[1].split("def _build_welcome_screen", 1)[0]
    assert "self.nav_scroll = ScrollFrame(self.sidebar, background=PANEL_BG)" in nav
    assert "self.nb.add(self._tab_v3v2(self.nb.page_area), '04   V3 → V2')" in workspace
    assert "page.tkraise()" in nav


def test_scroll_frames_support_middle_button_drag_and_standard_wheel():
    root = Path(__file__).resolve().parents[1]
    source = (root / "gui.py").read_text(encoding="utf-8")
    scroll = source.split("class ScrollFrame", 1)[1].split("class Section", 1)[0]
    assert "'<MouseWheel>'" in scroll
    assert "'<Button-4>'" in scroll and "'<Button-5>'" in scroll
    assert "'<Button-2>'" in scroll and "'<B2-Motion>'" in scroll
    assert "'<ButtonRelease-2>'" in scroll
    assert "self.canvas.yview_scroll(units, 'units')" in scroll


def test_settings_buttons_are_center_aligned_and_standard_ui_font_is_bolder():
    root = Path(__file__).resolve().parents[1]
    source = (root / "gui.py").read_text(encoding="utf-8")
    assert "text='⚙  Settings', width=132, height=36, anchor='center'" in source
    assert "text='⚙  Settings', width=132, height=34, anchor='center'" in source
    assert "kwargs['font'] = (font[0], font[1], 'bold')" in source


def test_full_navigation_labels_have_translations_in_all_requested_languages():
    from hfe_i18n import translate
    labels = ["✦   Quick Start", "01   Convert", "02   Build singer DB",
              "03   Pack & Install", "04   V3 → V2", "05   PC Requirements"]
    for language in ("ja", "id", "es", "zh"):
        for label in labels:
            assert translate(label, language) != label, (language, label)
