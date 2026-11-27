# Open-Source AI Video Generation Models — 36 GB / 1 TB Mac Studio Guide

> **Note:** Your current workspace terminal session is running on an `8 GB` Apple A18 Pro Mac, while your production machine is a **`36 GB` Unified Memory, `1 TB` SSD Mac Studio**. On `36 GB` unified memory (~30–32 GB usable GPU/VRAM), you can run **real Gemini-class open-source AI video models completely offline for `$0`**!

---

## 1. Best Open-Source Video Models for a 36 GB Mac Studio

| Model | Creator | Best Variant for 36 GB | Image-to-Video (I2V) | Native Audio? | Speed / Memory Sweet Spot | Hugging Face / GitHub Source |
|---|---|---|---|---|---|---|
| **Wan 2.2 (5B Hybrid)** | Alibaba | **`Wan 2.2 TI2V-5B`** (FP8 / MLX / GGUF) | **Yes** | No | **Best all-rounder on 36 GB** — fits comfortably without heavy swap | `Wan-AI/Wan2.2-TI2V-5B` |
| **Wan 2.1 / 2.2 (14B)** | Alibaba | **`14B` FP8 / Q4 GGUF** (`umt5_xxl_fp8` encoder) | **Yes** | No | Highest cinematic quality, tight fit (~30 GB), slower (~several min/clip) | `Wan-AI/Wan2.1-I2V-14B-480P` / `Wan-AI/Wan2.2-I2V-A14B` |
| **LTX-2 / LTX-2.3 / 2.5** | Lightricks | **Quantized `Q4` MLX / FP8** (`LTX-2.3-mlx-q4`) | **Yes** | **Yes** (joint A/V) | **Fastest on Apple Silicon via MLX** (`480p`/`768p` target) | `mlx-community/ltx-2.5-mlx`, `Lightricks/LTX-Video` |
| **HunyuanVideo** | Tencent | **`1.5` (8.3B) / `13B` FP8** | Yes | No | Great physics/motion; use FP8 + ComfyUI offloading | `tencent/HunyuanVideo` |

### Key 36 GB Optimization Rules
1. **Generate at `480p` (`832×480` or `768×432`) first**, then let our `scripts/assemble_day01_matched_video.py` upscale cleanly to **`1920×1080`** (`lanczos` / `libx264`). Native `1080p` diffusion on 36 GB will trigger SSD swap!
2. **Always use Quantized Weights (`Q4` MLX, `FP8`, or `GGUF`)** for both the diffusion backbone and text encoder (`umt5_xxl_fp8`).
3. **Prefer Apple MLX (`mlx-video`)** for speed and stability, or **ComfyUI (MPS)** for drag-and-drop Image-to-Video workflows.

---

## 2. Option 1 (Fastest & Cleanest on Mac Studio): Apple MLX (`mlx-video`)

Apple's native **MLX** framework runs directly on Mac Studio unified memory without PyTorch CUDA-to-MPS overhead.

### Install on Your 36 GB Mac Studio
Run the prepared script [setup_mac_studio_36gb_video.sh](file:///Users/jethat13/Desktop/quantum-ai/Quantum-AI-Series/scripts/setup_mac_studio_36gb_video.sh), or run:
```bash
# 1. Install uv (fast Python package/env manager) + ffmpeg (if needed)
curl -LsSf https://astral.sh/uv/install.sh | sh
brew install ffmpeg   # optional if Homebrew is installed

# 2. Install Blaizzy/mlx-video (supports Wan 2.1/2.2 & LTX-2/2.3)
uv venv ~/mlx-video-env --python 3.12
source ~/mlx-video-env/bin/activate
uv pip install git+https://github.com/Blaizzy/mlx-video.git
```

### Example Commands
```bash
# Inspect all Image-to-Video & LoRA flags for your installed version:
python -m mlx_video.wan_2.generate --help
python -m mlx_video.ltx_2.generate --help

# Example LTX-2 generation:
python -m mlx_video.ltx_2.generate \
  --prompt "Slow camera push-in inside a dark quantum physics lab toward a golden dilution refrigerator, subtle cyan rim light" \
  -n 97 --width 768
```

*(Alternative dedicated repo for LTX-2.3/2.5 audio+video on Mac: `git clone https://github.com/appautomaton/ltx-video-mlx.git` and run via `uv run python generate.py "..."` using Hugging Face weights like `mlx-community/ltx-2.5-mlx` or `gajesh/LTX-2.3-mlx-q4`.)*

---

## 3. Option 2 (Best Visual Node Control for I2V): ComfyUI + Wan 2.2 (5B / 14B FP8)

If you want visual node graphs specifically for turning our Day 1 images (`IMG-01`–`IMG-08`) into motion clips (`VID-01`–`VID-08`):

```bash
git clone https://github.com/comfyanonymous/ComfyUI.git
cd ComfyUI
python3 -m venv venv && source venv/bin/activate
pip install torch torchvision torchaudio
pip install -r requirements.txt
python main.py --force-fp16
```
1. Install **ComfyUI-Manager** + **ComfyUI-GGUF** (or Kijai's `ComfyUI-WanVideoWrapper`).
2. Download **`Wan 2.2 TI2V-5B`** (fast, fits easily in 36 GB) or **`Wan 2.1 / 2.2 I2V-14B` (`FP8` / `Q4_K_M` GGUF)** + `umt5_xxl_fp8_e4m3fn` text encoder from Hugging Face.
3. Tip for Apple Silicon MPS: if later frames show color noise artifacts, switch your `KSampler` to standard `euler` or `uni_pc`.

---

## 4. Option 3 (Zero-Code Native Mac App): `LTX Video Generator` / `Draw Things`

- **Phosphene / LTX Video Generator for Mac** (open-source SwiftUI MLX wrappers on GitHub) bundle `LTX-2 / 2.3 / 2.5` with GUI memory caps tuned for 32–36 GB Macs.
- **Draw Things** (free Mac App Store) also runs Wan / LTX / HunyuanVideo models natively on Metal with zero terminal setup.

---

## 5. Plugging Clips Back Into Your Quantum AI Pipeline

Once you generate `VID-01`–`VID-08` on your 36 GB Mac Studio (`~480p` or `768p` MP4s), save them into:
`Quantum-AI-Series/09-Generated-Assets/Day-01/Videos/` (matching the filenames in `09-Generated-Assets/Day-01/README.md`) and run:

```bash
python3 scripts/assemble_day01_matched_video.py
```

The script **automatically detects the real AI video clips** in `Videos/`, scales them to `1920×1080`, syncs every clip cleanly to your existing neural Hindi+English voiceovers (`VO-Scene-01.wav`–`VO-Scene-10.wav`) and BGM, and re-exports your final `1080p` episode!
