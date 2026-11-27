#!/usr/bin/env bash
set -euo pipefail

# Setup Open-Source Local AI Video Generation on a 36 GB / 1 TB Apple Silicon Mac Studio
# Installs uv + Python 3.12 venv + Blaizzy/mlx-video (Wan 2.1/2.2 & LTX-2 native Apple MLX)

VENV_DIR="${HOME}/mlx-video-env"

echo "=== Step 1: Checking uv package manager ==="
if ! command -v uv >/dev/null 2>&1; then
  echo "Installing uv..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="${HOME}/.local/bin:${HOME}/.cargo/bin:${PATH}"
fi

echo "=== Step 2: Creating Python 3.12 MLX environment at $VENV_DIR ==="
uv venv "$VENV_DIR" --python 3.12

echo "=== Step 3: Installing Apple Silicon MLX video package (Wan 2.1/2.2 & LTX-2) ==="
uv pip install --python "$VENV_DIR/bin/python" "git+https://github.com/Blaizzy/mlx-video.git"

echo ""
echo "=== Setup Complete! ==="
echo "Activate anytime on your 36 GB Mac Studio with:"
echo "  source $VENV_DIR/bin/activate"
echo ""
echo "Check available Wan 2 / LTX-2 CLI flags:"
echo "  python -m mlx_video.wan_2.generate --help"
echo "  python -m mlx_video.ltx_2.generate --help"
