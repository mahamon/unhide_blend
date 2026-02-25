"""Find hidden .blend files recursively in a directory."""

import os
import ctypes
import ctypes.wintypes

FILE_ATTRIBUTE_HIDDEN = 0x2
INVALID_FILE_ATTRIBUTES = 0xFFFFFFFF

_GetFileAttributesW = ctypes.windll.kernel32.GetFileAttributesW
_GetFileAttributesW.argtypes = [ctypes.wintypes.LPCWSTR]
_GetFileAttributesW.restype = ctypes.wintypes.DWORD


def is_hidden(filepath):
    """Check if a file has the Windows hidden attribute set."""
    attrs = _GetFileAttributesW(filepath)
    if attrs == INVALID_FILE_ATTRIBUTES:
        return False
    return bool(attrs & FILE_ATTRIBUTE_HIDDEN)


def find_hidden_blend_files(folder):
    """Recursively find all hidden .blend files in the given folder.

    Returns a list of absolute file paths.
    """
    hidden_files = []
    for root, _dirs, files in os.walk(folder):
        for name in files:
            if name.lower().endswith(".blend"):
                filepath = os.path.join(root, name)
                if is_hidden(filepath):
                    hidden_files.append(filepath)
    return hidden_files
