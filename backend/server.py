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
from pathlib import Path
from typing import Optional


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
