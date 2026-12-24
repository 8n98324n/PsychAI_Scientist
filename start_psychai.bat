@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================================
echo   PsychAI Scientist — Local Workbench Launcher
echo   URL: http://127.0.0.1:8767
echo ============================================================
start "" http://127.0.0.1:8767

where python >nul 2>nul
if %errorlevel%==0 (
    python backend\server.py
    goto :eof
)

if exist "%USERPROFILE%\anaconda3\python.exe" (
    "%USERPROFILE%\anaconda3\python.exe" backend\server.py
    goto :eof
)

if exist "%USERPROFILE%\miniconda3\python.exe" (
    "%USERPROFILE%\miniconda3\python.exe" backend\server.py
    goto :eof
)

echo [Info] Trying WSL Python...
wsl bash -lc "python3 \"$(wslpath -a '%~dp0backend\server.py')\""
pause
