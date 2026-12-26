#!/usr/bin/env python3
"""First-run zero-install bootstrapper for PsychAI Scientist (PsychAI Scientist).

Automatically ensures:
  1. The `psychai` Python library is available (local sibling repo OR downloaded ZIP into .runtime/psychai — no Git needed).
  2. Pre-trained multimodal models (MediaPipe Face/Pose + IS2AI Thermal dlib) are cached locally.
"""
from __future__ import annotations

import os
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
RUNTIME_DIR = ROOT_DIR / ".runtime"
MODELS_DIR = RUNTIME_DIR / "models"
THERMAL_MODELS_DIR = MODELS_DIR / "thermal"

PSYCHAI_ZIP_URL = "https://github.com/8n98324n/psychai/archive/refs/heads/main.zip"

MODEL_ASSETS = [
    (
        MODELS_DIR / "face_landmarker.task",
        [
            "https://github.com/8n98324n/PsychAI_Scientist/releases/download/models-v1/face_landmarker.task",
            "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
        ],
        True,
    ),
    (
        MODELS_DIR / "pose_landmarker_lite.task",
        [
            "https://github.com/8n98324n/PsychAI_Scientist/releases/download/models-v1/pose_landmarker_lite.task",
            "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task",
        ],
        True,
    ),
    (
        THERMAL_MODELS_DIR / "dlib_face_detector.svm",
        [
            "https://github.com/8n98324n/PsychAI_Scientist/releases/download/models-v1/dlib_face_detector.svm",
            "https://raw.githubusercontent.com/IS2AI/thermal-facial-landmarks-detection/main/models/dlib_face_detector.svm",
        ],
        True,
    ),
    (
        THERMAL_MODELS_DIR / "dlib_landmark_predictor.dat",
        [
            "https://github.com/8n98324n/PsychAI_Scientist/releases/download/models-v1/dlib_landmark_predictor.dat",
        ],
        False,  # Optional 201 MB thermal-specific model; falls back gracefully if Release asset not uploaded yet
    ),
]


def _download(url: str, dest: Path, label: str) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "PsychAI-RA-Bootstrap/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            total = int(resp.headers.get("Content-Length") or 0)
            done = 0
            with open(tmp, "wb") as f:
                while True:
                    chunk = resp.read(256 * 1024)
                    if not chunk:
                        break
                    f.write(chunk)
                    done += len(chunk)
                    if total > 0:
                        pct = min(100, int(done * 100 / total))
                        sys.stdout.write(f"\r  [下載中] {label}: {pct:3d}% ({done/1e6:.1f}/{total/1e6:.1f} MB)")
                        sys.stdout.flush()
        if total > 0:
            print()
        tmp.replace(dest)
        return True
    except Exception:
        if tmp.exists():
            try:
                tmp.unlink()
            except Exception:
                pass
        return False


def ensure_psychai_library() -> Path | None:
    """Locate sibling psychai/src or download the official psychai ZIP into .runtime/psychai."""
    candidates = [
        ROOT_DIR.parent / "psychai" / "psychai" / "src",
        ROOT_DIR.parent / "psychai" / "src",
        RUNTIME_DIR / "psychai" / "psychai-main" / "psychai" / "src",
        RUNTIME_DIR / "psychai" / "psychai-main" / "src",
    ]
    for c in candidates:
        if (c / "psychai").is_dir():
            return c

    print("[PsychAI Scientist] 首次啟動：正在下載 psychai 核心分析函式庫（免安裝 Git）...")
    zip_p = RUNTIME_DIR / "psychai_main.zip"
    if not _download(PSYCHAI_ZIP_URL, zip_p, "psychai library"):
        print("  [警告] 無法連線下載 psychai，將以基礎模式啟動。")
        return None
    extract_dir = RUNTIME_DIR / "psychai"
    if extract_dir.exists():
        shutil.rmtree(extract_dir, ignore_errors=True)
    with zipfile.ZipFile(zip_p, "r") as zf:
        zf.extractall(extract_dir)
    try:
        zip_p.unlink()
    except Exception:
        pass
    for c in (extract_dir / "psychai-main" / "psychai" / "src", extract_dir / "psychai-main" / "src"):
        if (c / "psychai").is_dir():
            print(f"  [OK] psychai 已就緒：{c}")
            return c
    return None


def ensure_models(psychai_src: Path | None) -> None:
    """Download required multimodal models once and mirror into psychai/src/models if present."""
    for dest, urls, required in MODEL_ASSETS:
        # Reuse existing model if already bundled in psychai_src/models
        if psychai_src is not None:
            rel = dest.relative_to(MODELS_DIR)
            pkg_model = psychai_src / "models" / rel
            if pkg_model.exists() and pkg_model.stat().st_size > 1024:
                continue
        if dest.exists() and dest.stat().st_size > 1024:
            if psychai_src is not None:
                pkg_model = psychai_src / "models" / dest.relative_to(MODELS_DIR)
                if not pkg_model.exists():
                    pkg_model.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(dest, pkg_model)
            continue

        ok = False
        for u in urls:
            if _download(u, dest, dest.name):
                ok = True
                break
        if ok and psychai_src is not None:
            pkg_model = psychai_src / "models" / dest.relative_to(MODELS_DIR)
            pkg_model.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dest, pkg_model)
        elif not ok and required:
            print(f"  [提示] 暫時無法下載 {dest.name}，將於使用該模態時再重試。")


def main() -> None:
    RUNTIME_DIR.mkdir(parents=True, exist_ok=True)
    psychai_src = ensure_psychai_library()
    ensure_models(psychai_src)
    # Write resolved PYTHONPATH hint for the launcher
    if psychai_src is not None:
        (RUNTIME_DIR / "psychai_src.path").write_text(str(psychai_src), encoding="utf-8")


if __name__ == "__main__":
    main()
