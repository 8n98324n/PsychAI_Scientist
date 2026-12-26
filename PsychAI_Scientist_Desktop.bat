@echo off
chcp 65001 >nul
setlocal
set "APP_DIR=%~dp0"
set "URL=http://127.0.0.1:8767/"
set "APP_PROFILE=%LOCALAPPDATA%\PsychAI_Scientist_Desktop"

echo [PsychAI Scientist] Checking local backend on %URL% ...
powershell -NoProfile -Command "try { $r = Invoke-WebRequest -UseBasicParsing -Uri 'http://127.0.0.1:8767/api/health' -TimeoutSec 2; if ($r.StatusCode -eq 200) { exit 0 } else { exit 1 } } catch { exit 1 }"
if errorlevel 1 (
    echo [PsychAI Scientist] Starting local backend server in background...
    where python >nul 2>nul
    if not errorlevel 1 (
        start "" /B python "%APP_DIR%backend\server.py" > "%TEMP%\psychai_server.log" 2>&1
    ) else (
        start "" /B wsl bash -lc "python3 \"$(wslpath -a '%APP_DIR%backend\server.py')\"" > "%TEMP%\psychai_server.log" 2>&1
    )
    for /L %%i in (1,1,15) do (
        timeout /t 1 /nobreak >nul
        powershell -NoProfile -Command "try { $r = Invoke-WebRequest -UseBasicParsing -Uri 'http://127.0.0.1:8767/api/health' -TimeoutSec 1; if ($r.StatusCode -eq 200) { exit 0 } else { exit 1 } } catch { exit 1 }"
        if not errorlevel 1 goto :launch_app
    )
)

:launch_app
set "EDGE=%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"
if not exist "%EDGE%" set "EDGE=%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"
set "CHROME=%ProgramFiles%\Google\Chrome\Application\chrome.exe"
if not exist "%CHROME%" set "CHROME=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"

if exist "%EDGE%" (
    start "" "%EDGE%" --app="%URL%" --window-size=1480,940 --disable-extensions --no-first-run --no-default-browser-check --user-data-dir="%APP_PROFILE%"
    exit /b 0
)
if exist "%CHROME%" (
    start "" "%CHROME%" --app="%URL%" --window-size=1480,940 --disable-extensions --no-first-run --no-default-browser-check --user-data-dir="%APP_PROFILE%"
    exit /b 0
)
start "" "%URL%"
exit /b 0
