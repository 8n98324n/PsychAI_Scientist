# Copyright (c) 2026 Ivan Liu.
# Licensed under the GNU Affero General Public License v3.0 (AGPL-3.0).
"""PsychAI Scientist — Full 5-Stage Research Workbench powered by `psychai.workbench`.

Zero code duplication:
  - Imports `PsychAIWorkbenchApp` & `WorkbenchConfig` directly from `psychai.workbench`
  - Serves its own full 5-stage UI shell (`ui/index.html`) while reusing the
    shared UI component library and backend engine from `psychai.workbench`.

Run:
    python backend/server.py
Open:
    http://127.0.0.1:8767
"""

from __future__ import annotations

import os
import sys
import urllib.parse
import zipfile
from pathlib import Path
from typing import Optional


def _resolve_effective_data_dir(app_root: Path, explicit_data_dir: Optional[Path]) -> Path:
    if explicit_data_dir is not None:
        return explicit_data_dir.resolve()
    ini_p = app_root / "launcher.local.ini"
    if ini_p.exists():
        for line in ini_p.read_text(encoding="utf-8", errors="ignore").splitlines():
            s = line.strip()
            if s and not s.startswith("#") and "=" in s:
                k, v = s.split("=", 1)
                if k.strip() == "PSYCHAI_DATA_DIR" and v.strip():
                    raw = v.strip().strip('"').strip("'")
                    if os.name != "nt" and len(raw) >= 3 and raw[1] == ":" and raw[2] in ("\\", "/"):
                        raw = f"/mnt/{raw[0].lower()}/{raw[3:].replace(chr(92), '/')}"
                    p = Path(raw).expanduser()
                    if p.exists():
                        return p.resolve()
    return app_root.resolve()


def _ensure_bundled_demo_project(app_root: Path, data_dir: Path) -> None:
    """First-run offline bootstrap: unpack bundled Ch 12-15 Multimodal Demo Project & Dataset."""
    demo_assets = app_root / "demo_assets"
    tpl_path = demo_assets / "project_state.template.json"
    if not tpl_path.is_file():
        return

    projects_dir = data_dir / "projects"
    target_proj_dir = projects_dir / "demo_multimodal"
    target_state = target_proj_dir / "project_state.json"
    # Skip if already unpacked (or if author's original proj_my17wdgl already exists locally)
    if target_state.is_file() or (projects_dir / "proj_my17wdgl" / "project_state.json").is_file():
        return

    try:
        ds_root = data_dir / "datasets_downloads"
        demo_data_dir = ds_root / "PsychAI_OmniDemo_v1"
        data_zip = demo_assets / "PsychAI_OmniDemo_v1.zip"
        if data_zip.is_file() and not demo_data_dir.is_dir():
            ds_root.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(data_zip, "r") as zf:
                names = zf.namelist()
                has_top = any(n.startswith("PsychAI_OmniDemo_v1/") for n in names)
                zf.extractall(ds_root if has_top else demo_data_dir)

        ws_dir = target_proj_dir / "workspace"
        ws_dir.mkdir(parents=True, exist_ok=True)
        out_zip = demo_assets / "demo_multimodal_outputs.zip"
        if out_zip.is_file() and not (ws_dir / "psychai_outputs").is_dir():
            with zipfile.ZipFile(out_zip, "r") as zf:
                zf.extractall(ws_dir)

        ws_str = str(ws_dir.resolve())
        dd_str = str(demo_data_dir.resolve())
        raw = tpl_path.read_text(encoding="utf-8")
        raw = raw.replace("{{WORKSPACE_URL}}", urllib.parse.quote(ws_str, safe=""))
        raw = raw.replace("{{DATA_DIR_URL}}", urllib.parse.quote(dd_str, safe=""))
        raw = raw.replace("{{WORKSPACE_JSON}}", ws_str.replace("\\", "\\\\"))
        raw = raw.replace("{{DATA_DIR_JSON}}", dd_str.replace("\\", "\\\\"))
        raw = raw.replace("{{WORKSPACE}}", ws_str.replace("\\", "\\\\"))
        raw = raw.replace("{{DATA_DIR}}", dd_str.replace("\\", "\\\\"))

        tmp = target_state.with_suffix(".json.tmp")
        tmp.write_text(raw, encoding="utf-8")
        tmp.replace(target_state)
        print(f"[PsychAI Scientist] Bundled multimodal tutorial project ready: {target_state}")
    except Exception as exc:
        print(f"[PsychAI Scientist] Warning: could not unpack bundled demo project: {exc}")


def _ensure_psychai_importable(app_root: Path) -> None:
    """Allow seamless local development when `psychai` is cloned alongside `psychai_scientist`."""
    candidates = [
        app_root.parent / "psychai" / "src",
        app_root / ".runtime" / "psychai" / "psychai-main" / "src",
        app_root / ".runtime" / "psychai" / "src",
    ]
    env_psychai = os.environ.get("PSYCHAI_SRC_DIR", "").strip().strip('"').strip("'")
    if env_psychai:
        candidates.insert(0, Path(env_psychai).expanduser())
    for cand in candidates:
        if cand.is_dir() and str(cand) not in sys.path:
            sys.path.insert(0, str(cand))


class PsychAIScientistApplication:
    """Standalone OOP entrypoint for PsychAI Scientist."""

    DEFAULT_HOST = "127.0.0.1"
    DEFAULT_PORT = 8767

    def __init__(self, app_root: Optional[Path] = None) -> None:
        self.app_root = (app_root or Path(__file__).resolve().parent.parent).resolve()
        _ensure_psychai_importable(self.app_root)

    def run(self) -> None:
        try:
            from psychai.workbench import PsychAIWorkbenchApp, WorkbenchConfig
        except ImportError as exc:
            raise RuntimeError(
                "Cannot import `psychai.workbench`. Please install `psychai` "
                "(`pip install -e ../psychai` or `pip install git+https://github.com/8n98324n/psychai.git`)."
            ) from exc

        host = os.environ.get("PSYCHAI_HOST", self.DEFAULT_HOST)
        port = int(os.environ.get("PSYCHAI_PORT", str(self.DEFAULT_PORT)))
        data_dir_env = os.environ.get("PSYCHAI_DATA_DIR", "").strip()
        data_dir = Path(data_dir_env).expanduser() if data_dir_env else None
        _ensure_bundled_demo_project(self.app_root, _resolve_effective_data_dir(self.app_root, data_dir))

        cfg = WorkbenchConfig(
            app_name="PsychAI Scientist",
            profile_id=os.environ.get("PSYCHAI_APP_PROFILE", "psychai_scientist").strip() or "psychai_scientist",
            app_root=self.app_root,
            app_ui_dir=self.app_root / "ui",
            data_dir=data_dir,
            host=host,
            port=port,
        )
        PsychAIWorkbenchApp(cfg).run(open_browser=False)


def main() -> None:
    PsychAIScientistApplication().run()


if __name__ == "__main__":
    main()
