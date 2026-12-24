<#
.SYNOPSIS
  Build a 100% self-contained portable (免安裝綠色版) PsychAI_Scientist.exe bundle
  that runs on ANY Windows 10/11 PC without installing Python, WSL, or any runtime.

.USAGE
  Run once when connected to normal Wi-Fi:
    powershell -ExecutionPolicy Bypass -File .\desktop\build_portable_exe.ps1
#>
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $Root

$Py = $null
foreach ($cand in @(
    "$env:USERPROFILE\anaconda3\python.exe",
    "$env:USERPROFILE\miniconda3\python.exe",
    "python"
)) {
    if ($cand -eq "python" -or (Test-Path $cand)) {
        try {
            $ver = & $cand --version 2>&1
            if ($ver -match "Python 3\.") { $Py = $cand; break }
        } catch {}
    }
}

if (-not $Py) {
    Write-Error "找不到 Windows 版 Python 3（請使用 Anaconda Prompt 或安裝 Python 3 後再執行此打包腳本）。"
    exit 1
}

Write-Host "[1/3] Using Python: $Py" -ForegroundColor Cyan
& $Py -m pip show pyinstaller >$null 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "[2/3] Installing PyInstaller..." -ForegroundColor Yellow
    & $Py -m pip install --upgrade pyinstaller
}

Write-Host "[3/3] Packaging portable PsychAI_Scientist (zero-install folder)..." -ForegroundColor Green
& $Py -m PyInstaller `
    --noconfirm `
    --clean `
    --onedir `
    --windowed `
    --name "PsychAI_Scientist" `
    --add-data "ui_prototype;ui_prototype" `
    --add-data "designer;designer" `
    --paths "backend" `
    "desktop\portable_entry.py"

Write-Host ""
Write-Host "DONE! Portable bundle created at: $Root\dist\PsychAI_Scientist\PsychAI_Scientist.exe" -ForegroundColor Green
Write-Host "Zip the entire dist\PsychAI_Scientist folder and share to ANY Windows 10/11 PC — zero install required!" -ForegroundColor Green
