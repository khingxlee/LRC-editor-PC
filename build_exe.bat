@echo off
cd /d "%~dp0"
if not exist .venv python -m venv .venv
call .venv\Scripts\activate.bat
pip install -r requirements.txt pyinstaller
pyinstaller --noconfirm --clean --noconsole --name LRCEditor --add-data "ui;ui" --collect-all webview app.py
echo.
echo Done. Your app is in dist\LRCEditor\LRCEditor.exe
pause
