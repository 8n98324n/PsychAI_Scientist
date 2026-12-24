@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
cd /d "%~dp0"

title PsychAI Scientist (PsychAI RA)
echo ============================================================
echo   PsychAI Scientist (PsychAI RA)
echo   Windows 免安裝一鍵啟動器 (Zero-Install Portable Launcher)
echo ============================================================
echo.

set "RUNTIME_DIR=%~dp0.runtime"
set "UV_DIR=%RUNTIME_DIR%\uv"
set "UV_EXE=%UV_DIR%\uv.exe"
set "VENV_DIR=%RUNTIME_DIR%\venv"
set "PY_EXE=%VENV_DIR%\Scripts\python.exe"
set "STAMP_FILE=%RUNTIME_DIR%\deps_installed.stamp"

if not exist "%RUNTIME_DIR%" mkdir "%RUNTIME_DIR%"

REM 1. Ensure portable uv.exe inside .runtime\uv (no system install required!)
if not exist "%UV_EXE%" (
    echo [1/4] 首次啟動：正在下載輕量執行引擎 uv (~15 MB，免裝 Python/Conda)...
    if not exist "%UV_DIR%" mkdir "%UV_DIR%"
    powershell -NoProfile -ExecutionPolicy Bypass -Command ^
      "$ProgressPreference='SilentlyContinue'; $zip='%UV_DIR%\uv.zip'; " ^
      "Invoke-WebRequest -Uri 'https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-pc-windows-msvc.zip' -OutFile $zip -TimeoutSec 60; " ^
      "Expand-Archive -Path $zip -DestinationPath '%UV_DIR%' -Force; " ^
      "$found = Get-ChildItem -Path '%UV_DIR%' -Filter 'uv.exe' -Recurse | Select-Object -First 1; " ^
      "if ($found -and $found.FullName -ne '%UV_EXE%') { Copy-Item $found.FullName '%UV_EXE%' -Force }; " ^
      "Remove-Item $zip -Force -ErrorAction SilentlyContinue"
    if not exist "%UV_EXE%" (
        echo [錯誤] 無法下載 uv.exe，請確認網路連線後重試。
        pause
        exit /b 1
    )
)

REM 2. Create isolated portable Python 3.12 virtual environment
if not exist "%PY_EXE%" (
    echo [2/4] 首次啟動：正在建立獨立 Python 3.12 執行環境...
    "%UV_EXE%" venv "%VENV_DIR%" --python 3.12
    if errorlevel 1 (
        echo [錯誤] 建立 Python 環境失敗，請檢查網路連線。
        pause
        exit /b 1
    )
)

REM 3. Install precompiled dependencies once (using dlib-bin, zero C++ compilation)
if not exist "%STAMP_FILE%" (
    echo [3/4] 首次啟動：正在安裝預編譯分析套件（約 1-2 分鐘，之後啟動僅需 3 秒）...
    "%UV_EXE%" pip install --python "%PY_EXE%" -r "%~dp0requirements-portable.txt"
    if errorlevel 1 (
        echo [提示] 嘗試切換清華大學 PyPI 鏡像加速下載...
        "%UV_EXE%" pip install --python "%PY_EXE%" --default-index https://pypi.tuna.tsinghua.edu.cn/simple -r "%~dp0requirements-portable.txt"
        if errorlevel 1 (
            echo [錯誤] 套件安裝失敗，請檢查網路連線後重試。
            pause
            exit /b 1
        )
    )
    echo ok > "%STAMP_FILE%"
)

REM 4. Bootstrap psychai library & multimodal models
echo [4/4] 檢查核心函式庫與預訓練模型...
"%PY_EXE%" "%~dp0scripts\bootstrap_models.py"

if exist "%RUNTIME_DIR%\psychai_src.path" (
    set /p PSYCHAI_SRC=<"%RUNTIME_DIR%\psychai_src.path"
    set "PYTHONPATH=!PSYCHAI_SRC!;%PYTHONPATH%"
)

echo.
echo ============================================================
echo   PsychAI Scientist 已就緒！
echo   瀏覽器即將開啟：http://127.0.0.1:8767
echo   （使用期間請保持此視窗開啟；關閉此視窗即停止服務）
echo ============================================================
start "" "http://127.0.0.1:8767"
"%PY_EXE%" "%~dp0backend\server.py"
pause
