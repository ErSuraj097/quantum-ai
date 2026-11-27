#!/usr/bin/env bash
set -euo pipefail

export PATH="$HOME/.local/bin:$PATH"

# Day 01 Automated Media Generation + Audio-Video Sync Assembly
# Requires: gemini-api CLI, GEMINI_API_KEY, ffmpeg, ffprobe, python3 (and librsvg)

BASE_DIR="$(cd "$(dirname "$0")/.." && pwd)"
ASSETS_DIR="$BASE_DIR/09-Generated-Assets/Day-01"
IMG_DIR="$ASSETS_DIR/Images"
VID_DIR="$ASSETS_DIR/Videos"
AUD_DIR="$ASSETS_DIR/Audio"
SCENE_TXT_DIR="$BASE_DIR/08-Voiceovers/Day-01/scenes"
PUB_DIR="$BASE_DIR/13-Published-Videos/Day-01"

mkdir -p "$IMG_DIR" "$VID_DIR" "$AUD_DIR" "$PUB_DIR"

if ! command -v gemini-api >/dev/null 2>&1; then
  echo "ERROR: gemini-api CLI is not installed. Run ./scripts/setup_gemini_pipeline.sh first."
  exit 1
fi

echo "=== Verifying Gemini API Auth ==="
gemini-api whoami

echo "=== Step 1: Generating Clean Scene-by-Scene Hindi+English Voiceovers ==="
for i in 01 02 03 04 05 06 07 08 09 10; do
  gemini-api tts -f "$SCENE_TXT_DIR/scene_${i}.txt" \
    -m gemini-3.8-flash-tts -v Kore \
    --out "$AUD_DIR/VO-Scene-${i}.wav"
done

gemini-api tts -f "$SCENE_TXT_DIR/short_01.txt" \
  -m gemini-3.8-flash-tts -v Kore \
  --out "$AUD_DIR/VO-Short-01.wav"

echo "=== Step 2: Generating Background Music (Lyria 3.5) ==="
gemini-api music \
  "Minimal ambient scientific documentary underscore, warm synth pads, soft clean electronic arpeggiator, curious and calm intellectual atmosphere, 85 BPM, instrumental only" \
  -m lyria-3.5 \
  --out "$AUD_DIR/Day-01-BGM-Main.wav"

echo "=== Step 3: Generating Day 01 1080p Video Clips (Gemini Omni 1.2 Flash) ==="
gemini-api video \
  "Use this image as the starting frame. Slow steady forward dolly camera moving past dark illuminated supercomputer server blades, warm amber and cool cyan LEDs softly blinking, shallow depth of field gently racking focus into a floating translucent 3D molecular orbital cloud drifting calmly in slow motion. No dialogue." \
  -m gemini-omni-1.2-flash \
  -i "$IMG_DIR/IMG-01-Supercomputer-Molecule.jpg" \
  --aspect-ratio 16:9 --resolution 1080p \
  --out "$VID_DIR/VID-01-Hook-Server-Molecule.mp4"

gemini-api video \
  "Use this image as the starting frame. Slow majestic push-in camera shot inside a dark clean quantum computing laboratory toward the golden multi-stage dilution refrigerator, subtle cool electric blue rim light gliding across the gold-plated copper plates, serene authoritative atmosphere. No dialogue." \
  -m gemini-omni-1.2-flash \
  -i "$IMG_DIR/IMG-02-Quantum-Lab-Fridge.jpg" \
  --aspect-ratio 16:9 --resolution 1080p \
  --out "$VID_DIR/VID-02-Lab-Reveal.mp4"

gemini-api video \
  "Use this image as the starting frame. Subtle dust motes floating slowly through a warm beam of tungsten light in front of a dark vintage physics chalkboard, ultra-slow gentle camera zoom-in, calm 1980s university documentary mood. No dialogue." \
  -m gemini-omni-1.2-flash \
  -i "$IMG_DIR/IMG-03-Feynman-Chalkboard.jpg" \
  --aspect-ratio 16:9 --resolution 1080p \
  --out "$VID_DIR/VID-03-Chalkboard-Atmosphere.mp4"

gemini-api video \
  "Use this image as the starting frame. Macro top-down glide over microscopic silicon chip circuitry, crisp warm amber light pulses traveling cleanly along straight orthogonal metallic pathways representing binary signals, steady smooth motion. No dialogue." \
  -m gemini-omni-1.2-flash \
  -i "$IMG_DIR/IMG-04-CPU-Transistor-Macro.jpg" \
  --aspect-ratio 16:9 --resolution 1080p \
  --out "$VID_DIR/VID-04-Transistor-Pulse.mp4"

gemini-api video \
  "Use this image as the starting frame. Slow subtle 15-degree orbital camera rotation around a golden quantum processor mount, delicate electric cyan and violet microwave wave pulses gently shimmering along superconducting resonators. No dialogue." \
  -m gemini-omni-1.2-flash \
  -i "$IMG_DIR/IMG-05-Superconducting-Chip.jpg" \
  --aspect-ratio 16:9 --resolution 1080p \
  --out "$VID_DIR/VID-05-Quantum-Chip-Orbit.mp4"

gemini-api video \
  "Use this image as the starting frame. Smooth top-down physics simulation of two circular cyan and violet ripples expanding across a dark obsidian surface, rising into one bright glowing peak in the center while outer ripples flatten out cleanly. No dialogue." \
  -m gemini-omni-1.2-flash \
  -i "$IMG_DIR/IMG-06-Wave-Interference.jpg" \
  --aspect-ratio 16:9 --resolution 1080p \
  --out "$VID_DIR/VID-06-Wave-Interference.mp4"

gemini-api video \
  "Use this image as the starting frame. Slow vertical tilt-down along the gleaming golden dilution refrigerator stack, delicate cold vapor wisps drifting gently near the lowest mixing chamber stage. No dialogue." \
  -m gemini-omni-1.2-flash \
  -i "$IMG_DIR/IMG-07-Dilution-Refrigerator.jpg" \
  --aspect-ratio 16:9 --resolution 1080p \
  --out "$VID_DIR/VID-07-Cryo-Decoherence.mp4"

gemini-api video \
  "Minimalist seamless loop of deep space black #050814 background with ultra-slow drifting faint quantum navy grid lines and soft out-of-focus electric cyan and violet micro-particles, low visual noise. No dialogue." \
  -m gemini-omni-1.2-flash \
  --aspect-ratio 16:9 --resolution 1080p \
  --out "$VID_DIR/VID-08-Ambient-Grid-Loop.mp4"

echo "=== Step 4: Assembling Perfectly Audio-Video Matched MP4s ==="
python3 "$BASE_DIR/scripts/assemble_day01_matched_video.py"
