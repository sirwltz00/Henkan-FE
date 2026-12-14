"""Appearance and accent helpers shared by Henkan FE GUI and tests."""
import re

APPEARANCE_MODES = ("System", "Light", "Dark")
DEFAULT_ACCENT = "#C0265E"
ACCENT_PRESETS = {
    "Rose": "#C0265E",
    "Blue": "#2563EB",
    "Violet": "#7C3AED",
    "Teal": "#0D9488",
    "Emerald": "#16A34A",
    "Orange": "#EA580C",
    "Red": "#DC2626",
    "Amber": "#D97706",
}


def normalize_appearance_mode(value, default="system"):
    fallback = str(default or "system").strip().lower()
    if fallback not in ("system", "light", "dark"):
        fallback = "system"
    mode = str(value or "").strip().lower()
    return mode if mode in ("system", "light", "dark") else fallback


def stored_appearance_mode(settings, fallback="system"):
    """Read legacy project metadata safely; current UI appearance is application-wide."""
    if not isinstance(settings, dict):
        settings = {}
    return normalize_appearance_mode(settings.get("appearance_mode"), fallback)


def normalize_hex_color(value, default=DEFAULT_ACCENT):
    """Normalize #RGB or #RRGGBB values without depending on a GUI library."""
    raw = str(value or "").strip()
    if re.fullmatch(r"#[0-9a-fA-F]{3}", raw):
        raw = "#" + "".join(ch * 2 for ch in raw[1:])
    if re.fullmatch(r"#[0-9a-fA-F]{6}", raw):
        return raw.upper()
    if default != raw:
        return normalize_hex_color(default, DEFAULT_ACCENT)
    return DEFAULT_ACCENT


def accent_hover_color(value):
    """Return a darker hover color with each RGB channel reduced by 14%."""
    color = normalize_hex_color(value)
    channels = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(channel * 0.82) for channel in channels)
