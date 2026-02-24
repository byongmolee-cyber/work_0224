@echo off
call .venv\Scripts\activate
pyinstaller --noconfirm --onefile --name translator_tool --add-data "app\templates;app\templates" --add-data "app\static;app\static" run_server.py
