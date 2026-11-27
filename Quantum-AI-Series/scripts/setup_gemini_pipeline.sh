#!/usr/bin/env bash
set -euo pipefail

# Setup prerequisites for Gemini API CLI + ffmpeg + librsvg on macOS
echo "=== Checking Prerequisites ==="

if ! command -v brew >/dev/null 2>&1; then
  echo "Homebrew not found. Install Homebrew first: https://brew.sh/"
else
  for pkg in ffmpeg librsvg; do
    if ! brew list "$pkg" >/dev/null 2>&1; then
      echo "Installing $pkg via Homebrew..."
      brew install "$pkg"
    else
      echo "$pkg already installed."
    fi
  done
fi

if ! command -v gemini-api >/dev/null 2>&1; then
  echo "Installing gemini-api CLI..."
  curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash
else
  echo "gemini-api already installed: $(command -v gemini-api)"
fi

echo ""
echo "Next step: Set your Google AI Studio API key and run Day 1 media generation:"
echo '  export GEMINI_API_KEY="YOUR_API_KEY"'
echo "  gemini-api whoami"
echo "  ./scripts/generate_day01_gemini_media.sh"
