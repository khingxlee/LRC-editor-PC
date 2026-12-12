"""
LRC Editor for PC
A desktop port of the Android "LRC Editor" app (create and edit .lrc lyric files).

Run from source:   python app.py
Packaged:          LRCEditor.exe  (built by GitHub Actions, see README)

The window is a fixed size (not resizable), about half the screen wide.
Change the four numbers below if you want a different size.
"""
import os
import sys
from pathlib import Path

import webview

# ---------------------------------------------------------------- window ----
WIDTH_FRACTION = 0.50   # window width  = 50% of the screen width
HEIGHT_FRACTION = 0.85  # window height = 85% of the screen height
MIN_W, MIN_H = 780, 600  # never smaller than this (the UI needs some room)

FROZEN = getattr(sys, "frozen", False)  # True inside the PyInstaller .exe
RES = Path(getattr(sys, "_MEIPASS", Path(__file__).parent.resolve()))

if sys.platform == "win32":
    DATA_DIR = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "LRCEditor"
else:
    DATA_DIR = Path.home() / ".lrceditor"
DATA_DIR.mkdir(parents=True, exist_ok=True)

if FROZEN:  # no console in the exe: keep messages in a log file
    try:
        sys.stdout = sys.stderr = open(DATA_DIR / "app.log", "a", buffering=1,
                                       encoding="utf-8")
    except Exception:
        pass


def screen_size():
    try:
        s = webview.screens[0]
        return int(s.width), int(s.height)
    except Exception:
        pass
    try:
        import ctypes
        u = ctypes.windll.user32
        return u.GetSystemMetrics(0), u.GetSystemMetrics(1)
    except Exception:
        return 1920, 1080


def window_size():
    sw, sh = screen_size()
    w = min(max(MIN_W, int(sw * WIDTH_FRACTION)), sw)
    h = min(max(MIN_H, int(sh * HEIGHT_FRACTION)), sh)
    return w, h


# ------------------------------------------------------------------- api ----
class Api:
    """Methods the page can call (window.pywebview.api.*)."""

    def __init__(self):
        self.last_dir = str(Path.home() / "Documents")
        if not Path(self.last_dir).exists():
            self.last_dir = str(Path.home())

    def save_file(self, name, text):
        """Show a Save As dialog and write the .lrc file. Returns the path or None."""
        win = webview.windows[0]
        try:
            kind = webview.FileDialog.SAVE
        except AttributeError:  # older pywebview
            kind = webview.SAVE_DIALOG
        res = win.create_file_dialog(
            kind, directory=self.last_dir, save_filename=name,
            file_types=("LRC lyrics (*.lrc)", "All files (*.*)"))
        if not res:
            return None
        path = Path(res if isinstance(res, str) else res[0])
        if not path.suffix:
            path = path.with_suffix(".lrc")
        path.write_text(text, encoding="utf-8")
        self.last_dir = str(path.parent)
        return str(path)


def main():
    w, h = window_size()
    webview.create_window(
        "LRC Editor",
        url=str(RES / "ui" / "index.html"),
        js_api=Api(),
        width=w, height=h,
        resizable=False,        # fixed size: cannot be resized or maximized
        confirm_close=True,     # asks before closing so work isn't lost by accident
        text_select=False,
    )
    webview.start(private_mode=False, storage_path=str(DATA_DIR / "webdata"))


if __name__ == "__main__":
    main()
