"""Register Henkan FE's bundled M PLUS 1p font without installing it system-wide."""
from __future__ import annotations

import ctypes
import ctypes.util
import os
from pathlib import Path
import sys


def register_app_fonts(font_dir: str | os.PathLike[str]) -> bool:
    """Register local M PLUS 1p faces for this process; return True when loaded."""
    root = Path(font_dir)
    files = [root / "MPLUS1p-Regular.ttf", root / "MPLUS1p-Bold.ttf"]
    existing = [path for path in files if path.is_file()]
    if len(existing) != len(files):
        return False

    if sys.platform == "win32":
        try:
            gdi32 = ctypes.windll.gdi32
            add_font = gdi32.AddFontResourceExW
            add_font.argtypes = [ctypes.c_wchar_p, ctypes.c_uint, ctypes.c_void_p]
            add_font.restype = ctypes.c_int
            loaded = 0
            for path in existing:
                loaded += bool(add_font(str(path), 0x10, None))  # FR_PRIVATE
            return loaded == len(existing)
        except (AttributeError, OSError):
            return False

    if sys.platform.startswith("linux"):
        try:
            library = ctypes.util.find_library("fontconfig")
            if not library:
                return False
            fontconfig = ctypes.CDLL(library)
            add_file = fontconfig.FcConfigAppFontAddFile
            add_file.argtypes = [ctypes.c_void_p, ctypes.c_char_p]
            add_file.restype = ctypes.c_int
            build_fonts = fontconfig.FcConfigBuildFonts
            build_fonts.argtypes = [ctypes.c_void_p]
            build_fonts.restype = ctypes.c_int
            loaded = 0
            for path in existing:
                loaded += bool(add_file(None, os.fsencode(path)))
            build_fonts(None)
            return loaded == len(existing)
        except (AttributeError, OSError):
            return False

    return False
