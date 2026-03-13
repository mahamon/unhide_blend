# BlendUnhide

BlendUnhide is a small Windows desktop app for finding hidden `.blend` files and removing the hidden attribute from them.

## What It Does

- Scans a selected folder recursively
- Finds `.blend` files marked as hidden on Windows
- Lets you select files individually or unhide all at once
- Provides a packaged `BlendUnhide.exe` for easy use

## Project Files

- `main.py` - Tkinter desktop UI
- `scanner.py` - finds hidden `.blend` files
- `unhider.py` - removes the hidden file attribute
- `BlendUnhide.spec` - PyInstaller build config
- `BlendUnhide.exe` - packaged Windows executable

## Requirements

- Windows
- Python 3
- `pyinstaller` if you want to build the executable yourself

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run From Source

```bash
python main.py
```

## Build Executable

```bash
pyinstaller BlendUnhide.spec
```

After building, the executable output will be available from the PyInstaller build output.

## How To Use

1. Open `BlendUnhide.exe` or run `python main.py`
2. Choose the folder you want to scan
3. Click `Search for Hidden .blend Files`
4. Select specific files or use `Unhide All`
5. Click the unhide action you want

## Notes

- This tool is intended for Windows because it uses Windows file attributes through `ctypes`
- Only `.blend` files are scanned
