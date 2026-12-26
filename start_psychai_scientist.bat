@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
cd /d "%~dp0"

set "ROOT_DIR=%~dp0"
if "%ROOT_DIR:~-1%"=="\" set "ROOT_DIR=%ROOT_DIR:~0,-1%"
set "RUNTIME_DIR=%ROOT_DIR%\.runtime"
set "UV_DIR=%RUNTIME_DIR%\uv"
set "UV_BIN=%UV_DIR%\uv.exe"
set "VENV_DIR=%RUNTIME_DIR%\venv"
set "PY_BIN=%VENV_DIR%\Scripts\python.exe"
set "STAMP_FILE=%RUNTIME_DIR%\deps_installed.stamp"

echo ============================================================
echo   PsychAI Scientist
echo   Windows 免安装一键启动器 (Zero-Install Portable Launcher)
echo ============================================================
echo.

if not exist "%RUNTIME_DIR%" mkdir "%RUNTIME_DIR%"

REM 1. Download portable uv binary (no Python / Conda / Git required)
if not exist "%UV_BIN%" (
    echo [1/4] 首次启动：正在下载轻量执行引擎 uv (~15 MB，免装 Python/Conda)...
    if not exist "%UV_DIR%" mkdir "%UV_DIR%"
    powershell -NoProfile -ExecutionPolicy Bypass -Command ^
        "$ProgressPreference='SilentlyContinue'; Invoke-WebRequest -Uri 'https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-pc-windows-msvc.zip' -OutFile '%UV_DIR%\uv.zip'; Expand-Archive -Path '%UV_DIR%\uv.zip' -DestinationPath '%UV_DIR%' -Force; Remove-Item '%UV_DIR%\uv.zip' -Force"
    if not exist "%UV_BIN%" (
        for /r "%UV_DIR%" %%F in (uv.exe) do copy /y "%%F" "%UV_BIN%" >nul
    )
    if not exist "%UV_BIN%" (
        echo [错误] 无法自动下载 uv，请检查网络连接后重试。
        pause
        exit /b 1
    )
)

REM 2. Create isolated portable Python 3.12 virtual environment
if not exist "%PY_BIN%" (
    echo [2/4] 首次启动：正在建立独立 Python 3.12 运行环境...
    "%UV_BIN%" venv "%VENV_DIR%" --python 3.12
    if errorlevel 1 (
        echo [错误] 建立便携 Python 环境失败，请检查网络连接。
        pause
        exit /b 1
    )
)

REM 3. Install precompiled dependencies once (using dlib-bin, zero compilation)
if not exist "%STAMP_FILE%" (
    echo [3/4] 首次启动：正在安装预编译分析套件（约 1-2 分钟，之后启动仅需 3 秒）...
    "%UV_BIN%" pip install --python "%PY_BIN%" -r "%ROOT_DIR%\requirements-portable.txt"
    if errorlevel 1 (
        echo [提示] 尝试切换清华大学 PyPI 镜像加速下载...
        "%UV_BIN%" pip install --python "%PY_BIN%" --default-index https://pypi.tuna.tsinghua.edu.cn/simple -r "%ROOT_DIR%\requirements-portable.txt"
        if errorlevel 1 (
            echo [错误] 依赖安装失败，请检查网络连接后重试。
            pause
            exit /b 1
        )
    )
    echo ok>"%STAMP_FILE%"
)

REM 4. Bootstrap psychai library & multimodal models (auto-fetches psychai from GitHub if needed)
echo [4/4] 检查核心函数库（psychai）与预训练模型...
"%PY_BIN%" "%ROOT_DIR%\scripts\bootstrap_models.py"

if exist "%RUNTIME_DIR%\psychai_src.path" (
    set /p PSYCHAI_SRC=<"%RUNTIME_DIR%\psychai_src.path"
    if defined PSYCHAI_SRC (
        if defined PYTHONPATH (
            set "PYTHONPATH=!PSYCHAI_SRC!;!PYTHONPATH!"
        ) else (
            set "PYTHONPATH=!PSYCHAI_SRC!"
        )
    )
)

echo.
echo ============================================================
echo   PsychAI Scientist 已就绪！
echo   浏览器即将开启：http://127.0.0.1:8767
echo   （使用期间请保持此窗口开启；关闭窗口即停止服务）
echo ============================================================
echo.

start "" http://127.0.0.1:8767
"%PY_BIN%" "%ROOT_DIR%\backend\server.py"
pause
