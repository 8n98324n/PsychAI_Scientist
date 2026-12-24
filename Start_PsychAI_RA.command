#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
ROOT_DIR="$(pwd)"
RUNTIME_DIR="$ROOT_DIR/.runtime"
UV_DIR="$RUNTIME_DIR/uv"
UV_BIN="$UV_DIR/uv"
VENV_DIR="$RUNTIME_DIR/venv"
PY_BIN="$VENV_DIR/bin/python"
STAMP_FILE="$RUNTIME_DIR/deps_installed.stamp"

echo "============================================================"
echo "  PsychAI Research Assistant (PsychAI RA)"
echo "  macOS 免安裝一鍵啟動器 (Zero-Install Portable Launcher)"
echo "============================================================"
echo ""

mkdir -p "$RUNTIME_DIR"

# 1. Download portable uv binary matching Apple Silicon (arm64) or Intel (x86_64)
if [ ! -x "$UV_BIN" ]; then
  echo "[1/4] 首次啟動：正在下載輕量執行引擎 uv (~15 MB，免裝 Python/Conda)..."
  mkdir -p "$UV_DIR"
  ARCH="$(uname -m)"
  if [ "$ARCH" = "arm64" ]; then
    UV_TAR="uv-aarch64-apple-darwin.tar.gz"
  else
    UV_TAR="uv-x86_64-apple-darwin.tar.gz"
  fi
  curl -fL --retry 3 "https://github.com/astral-sh/uv/releases/latest/download/${UV_TAR}" -o "$UV_DIR/uv.tar.gz"
  tar -xzf "$UV_DIR/uv.tar.gz" -C "$UV_DIR"
  FOUND_UV="$(find "$UV_DIR" -name uv -type f | head -n 1)"
  if [ -n "$FOUND_UV" ] && [ "$FOUND_UV" != "$UV_BIN" ]; then
    cp "$FOUND_UV" "$UV_BIN"
  fi
  chmod +x "$UV_BIN"
  rm -f "$UV_DIR/uv.tar.gz"
fi

# 2. Create isolated portable Python 3.12 virtual environment
if [ ! -x "$PY_BIN" ]; then
  echo "[2/4] 首次啟動：正在建立獨立 Python 3.12 執行環境..."
  "$UV_BIN" venv "$VENV_DIR" --python 3.12
fi

# 3. Install precompiled dependencies once (using dlib-bin, zero compilation)
if [ ! -f "$STAMP_FILE" ]; then
  echo "[3/4] 首次啟動：正在安裝預編譯分析套件（約 1-2 分鐘，之後啟動僅需 3 秒）..."
  if ! "$UV_BIN" pip install --python "$PY_BIN" -r "$ROOT_DIR/requirements-portable.txt"; then
    echo "[提示] 嘗試切換清華大學 PyPI 鏡像加速下載..."
    "$UV_BIN" pip install --python "$PY_BIN" --default-index https://pypi.tuna.tsinghua.edu.cn/simple -r "$ROOT_DIR/requirements-portable.txt"
  fi
  echo "ok" > "$STAMP_FILE"
fi

# 4. Bootstrap psychai library & multimodal models
echo "[4/4] 檢查核心函式庫與預訓練模型..."
"$PY_BIN" "$ROOT_DIR/scripts/bootstrap_models.py"

if [ -f "$RUNTIME_DIR/psychai_src.path" ]; then
  export PYTHONPATH="$(cat "$RUNTIME_DIR/psychai_src.path"):${PYTHONPATH:-}"
fi

echo ""
echo "============================================================"
echo "  PsychAI Research Assistant 已就緒！"
echo "  瀏覽器即將開啟：http://127.0.0.1:8767"
echo "  （使用期間請保持此終端機開啟；關閉視窗即停止服務）"
echo "============================================================"

(sleep 2 && open "http://127.0.0.1:8767" 2>/dev/null || true) &
exec "$PY_BIN" "$ROOT_DIR/backend/server.py"
