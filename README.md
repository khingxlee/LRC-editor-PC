# LRC Editor for PC

A Windows desktop version of the Android app [LRC Editor](https://github.com/Spikatrix/LRC-Editor) by Spikatrix. Create and edit `.lrc` lyric files: play a song, stamp each line as it's sung, fine-tune the times, and save.

The window has a **fixed size (about half your screen wide) and can't be resized**. It is light on resources: no models, no background work.

## How to use

1. Open **LRCEditor.exe** and click **New LRC file** (or **Open an .lrc file…** to edit an existing one).
2. Paste the lyrics, one line per row, and click **Continue**.
3. Click **Click here to select a song** and choose your audio file.
4. Press **Space** to play. At the start of each line, press **Enter** (or click **⏱ Stamp**). The next line is highlighted with a blue bar.
5. Fix mistakes: **+ / −** nudge a time (hold to move fast), **Re-stamp** replaces it, **▶** plays from that line.
6. Click **Done**, fill in the song details, and **Save…**.

Your work is auto-saved. If something closes unexpectedly, click **Restore last session** on the home screen.

### Shortcuts

| Key | Action |
|---|---|
| Space | Play / pause |
| Enter | Stamp the next line without a time |
| ← / → | Back / forward 5 seconds |
| Ctrl+S | Finish and save |
| Ctrl+A | Select all lines |
| Esc | Clear selection |
| Double-click a line | Edit its text |
| Click / Shift-click | Select lines |

### Features (ported from the Android app)

- Stamp, re-stamp, nudge (+/−, hold to repeat) and manually enter timestamps
- Select several lines: edit, insert before/after, copy, paste, delete (times only, or lines too), **batch edit** (shift many times at once)
- Open existing `.lrc` files (including multi-timestamp lines, metadata tags and `[offset:]`)
- Song metadata (title, artist, album, composer, creator), optional three-digit milliseconds and leading-space output
- Playback speed (50–200%, with or without pitch change) for stamping fast lyrics
- Light, Dark and Darker themes
- Settings for the +/− step and a **reaction-time compensation** (subtracts a few milliseconds from stamps to make up for your key-press delay)

Tip: for the most accurate timing, use a constant-bitrate MP3 or WAV/FLAC. Some compressed formats seek imprecisely.

## Get the .exe (built free on GitHub)

1. Create a new repository and upload everything in this folder, including the hidden `.github` folder (using `git` is easiest):
   ```bash
   git init
   git add .
   git commit -m "LRC Editor for PC"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/lrc-editor-pc.git
   git push -u origin main
   ```
2. Open the **Actions** tab → **Build Windows app** → **Run workflow**.
3. After a few minutes, download **LRCEditor-windows** from the finished run, unzip it, and run `LRCEditor\LRCEditor.exe`.

You can also build on your own PC with Python 3.11 installed: double-click `build_exe.bat`.

Windows may warn about an "unknown publisher" because the app isn't code-signed: click **More info → Run anyway**. The window uses Microsoft Edge WebView2, which is built into Windows 11 and most updated Windows 10 PCs (otherwise install the "WebView2 Runtime" from Microsoft).

## Run from source

```bash
pip install -r requirements.txt
python app.py
```

## Changing the window size

At the top of `app.py`:

```python
WIDTH_FRACTION = 0.50   # 50% of the screen width
HEIGHT_FRACTION = 0.85  # 85% of the screen height
MIN_W, MIN_H = 780, 600
```

The window is never smaller than `MIN_W × MIN_H`, because the interface needs that much room.

## License and credit

This app is a port of LRC Editor by [Spikatrix](https://github.com/Spikatrix), which is licensed under the **GNU GPL v3**. Because it is derived from that work, this project must also be GPL-3.0. On GitHub, use **Add file → Create new file**, name it `LICENSE`, then click **Choose a license template** and pick *GNU General Public License v3.0*.
