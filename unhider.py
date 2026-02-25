"""Remove the Windows hidden attribute from files."""

import ctypes
import ctypes.wintypes

FILE_ATTRIBUTE_HIDDEN = 0x2
INVALID_FILE_ATTRIBUTES = 0xFFFFFFFF

_GetFileAttributesW = ctypes.windll.kernel32.GetFileAttributesW
_GetFileAttributesW.argtypes = [ctypes.wintypes.LPCWSTR]
_GetFileAttributesW.restype = ctypes.wintypes.DWORD

_SetFileAttributesW = ctypes.windll.kernel32.SetFileAttributesW
_SetFileAttributesW.argtypes = [ctypes.wintypes.LPCWSTR, ctypes.wintypes.DWORD]
_SetFileAttributesW.restype = ctypes.wintypes.BOOL


def unhide_file(filepath):
    """Remove the hidden attribute from a single file.

    Returns (filepath, True) on success, (filepath, False) on failure.
    """
    attrs = _GetFileAttributesW(filepath)
    if attrs == INVALID_FILE_ATTRIBUTES:
        return (filepath, False)

    new_attrs = attrs & ~FILE_ATTRIBUTE_HIDDEN
    result = _SetFileAttributesW(filepath, new_attrs)
    return (filepath, bool(result))


def unhide_files(filepaths):
    """Remove the hidden attribute from multiple files.

    Returns a list of (filepath, success) tuples.
    """
    results = []
    for filepath in filepaths:
        results.append(unhide_file(filepath))
    return results
