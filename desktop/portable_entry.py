"""Portable standalone entry point for PyInstaller-bundled PsychAI_Scientist.exe.

Starts the zero-dependency PsychAI backend server in-process and opens a clean
native desktop app window (Edge/Chrome --app mode) with zero installation.
"""
from __future__ import annotations

import os
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path


def _base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent.parent


def _bundle_dir() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent.parent


def _wait_health(url: str = "http://127.0.0.1:8767/api/health", retries: int = 30) -> bool:
    for _ in range(retries):
        try:
            with urllib.request.urlopen(url, timeout=0.8) as r:
                if r.status == 200:
                    return True
        except Exception:
            time.sleep(0.25)
    return False


def _open_app_window(url: str = "http://127.0.0.1:8767/") -> None:
    profile = Path(os.environ.get("LOCALAPPDATA", ".")) / "PsychAI_Scientist_Desktop"
    candidates = [
        Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / r"Microsoft\Edge\Application\msedge.exe",
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / r"Microsoft\Edge\Application\msedge.exe",
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / r"Google\Chrome\Application\chrome.exe",
    ]
    for browser in candidates:
        if browser.exists():
            subprocess.Popen([str(browser), f"--app={url}", "--window-size=1480,940", f"--user-data-dir={profile}"])
            return
    os.startfile(url)  # type: ignore[attr-defined]


def main() -> None:
    bundle = _bundle_dir()
    base = _base_dir()
    sys.path.insert(0, str(bundle / "backend"))
    sys.path.insert(0, str(base / "backend"))

    import server as srv  # noqa: E402

    # Point static UI to bundle and writable data (config/projects) next to the portable .exe
    srv.UI_DIR = (bundle / "ui_prototype") if (bundle / "ui_prototype").exists() else (base / "ui_prototype")
    srv.DESIGNER_DIR = (bundle / "designer") if (bundle / "designer").exists() else (base / "designer")
    srv.CONFIG_DIR = base / "config"
    srv.PROJECTS_DIR = base / "projects"
    srv.PERSONAL_SKILLS_FILE = srv.CONFIG_DIR / "personal_skills.json"
    srv.DESIGNER_SKILLS_FILE = srv.DESIGNER_DIR / "design_skills.json"
    srv.FINETUNE_PAIRS_FILE = srv.CONFIG_DIR / "finetune_pairs.jsonl"
    srv.GLOBAL_LOG_FILE = srv.PROJECTS_DIR / "_activity_log.jsonl"

    if not _wait_health(retries=2):
        t = threading.Thread(target=srv.main, daemon=True)
        t.start()
        _wait_health(retries=30)

    _open_app_window()

    # Keep portable backend alive while the user uses the app
    try:
        while True:
            time.sleep(3600)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
