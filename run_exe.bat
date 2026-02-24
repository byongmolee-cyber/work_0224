@echo off
setlocal enabledelayedexpansion

set EXE=dist\translator_tools.exe
if not exist "%EXE%" set EXE=dist\translator_tool.exe
set PORT=8010

if not exist "%EXE%" (
  echo [ERROR] Executable not found. Run build_exe.bat first.
  exit /b 1
)

set LOGFILE=%~dp0run_exe.log
if exist "%LOGFILE%" del "%LOGFILE%"

echo [INFO] Starting %EXE% on port %PORT%
start "translator_tool" "%EXE%" --port %PORT% --no-browser > "%LOGFILE%" 2>&1

timeout /t 2 /nobreak > nul

echo [INFO] Server is running: http://127.0.0.1:%PORT%
start "" http://127.0.0.1:%PORT%
exit /b 0