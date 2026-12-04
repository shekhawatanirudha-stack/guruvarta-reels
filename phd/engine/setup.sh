#!/usr/bin/env bash
# One-time setup per run: fonts (npm @fontsource), Playwright, Pillow/numpy. Safe to rerun.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
mkdir -p "$ROOT/build/fonts"
cd "$ROOT/build/fonts"
[ -f package.json ] || npm init -y >/dev/null 2>&1
[ -d node_modules/@fontsource/caveat ] || npm i --silent @fontsource/bricolage-grotesque @fontsource/caveat @fontsource/inter >/dev/null 2>&1
python3 -c "import playwright" 2>/dev/null || pip install --quiet --break-system-packages playwright
python3 -c "import numpy, PIL" 2>/dev/null || pip install --quiet --break-system-packages numpy pillow
if ! ls /usr/bin/google-chrome /usr/bin/chromium /usr/bin/chromium-browser >/dev/null 2>&1; then
  python3 -m playwright install chromium >/dev/null 2>&1 || python3 -m playwright install --with-deps chromium
fi
command -v ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
echo "setup ok"
