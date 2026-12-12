"""Small appearance-mode helpers shared by the Henkan FE GUI and tests.

Keep the accepted modes aligned with CustomTkinter 5.2.x.  No 6.x-only
widgets or methods are required by this module.
"""

APPEARANCE_MODES = ("System", "Light", "Dark")


def normalize_appearance_mode(value, default="system"):
    """Return a CustomTkinter-compatible mode, falling back safely on bad data."""
    fallback = str(default or "system").strip().lower()
    if fallback not in ("system", "light", "dark"):
        fallback = "system"
    mode = str(value or "").strip().lower()
    return mode if mode in ("system", "light", "dark") else fallback


def stored_appearance_mode(settings, fallback="system"):
    """Read a project theme without allowing malformed project values to break startup."""
    if not isinstance(settings, dict):
        settings = {}
    return normalize_appearance_mode(settings.get("appearance_mode"), fallback)
