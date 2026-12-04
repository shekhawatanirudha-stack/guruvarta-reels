#!/usr/bin/env bash
# Usage: ./build.sh <reel_dir containing script.py and panel.py> <output.mp4>
# Renders a 1080x1920 notebook reel with sound. Needs python3 (matplotlib, numpy, pillow) and ffmpeg.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$(dirname "$2")"; SRC="$(cd "$1" && pwd)"; OUT="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
NAME="$(basename "$SRC")"
mkdir -p "$ROOT/build/$NAME"; cd "$ROOT/build/$NAME"
REEL="$ROOT/build/reel_${NAME}.py"
cat "$ROOT/engine/head.py" "$SRC/script.py" "$ROOT/engine/schedule.py" "$ROOT/engine/notebook.py" \
    "$ROOT/engine/hook.py" "$SRC/panel.py" "$ROOT/engine/ending.py" > "$REEL"
INFO=$(python3 "$REEL" info 2>/dev/null)
FRAMES=$(python3 -c "import json,sys;print(json.loads(sys.argv[1])['frames'])" "$INFO")
HALF=$((FRAMES / 2))
( python3 "$REEL" vid 0 $HALF p1.tmp.mp4 2>/dev/null && mv p1.tmp.mp4 p1.mp4 ) &
( python3 "$REEL" vid $HALF $FRAMES p2.tmp.mp4 2>/dev/null && mv p2.tmp.mp4 p2.mp4 ) &
wait
test -f p1.mp4 && test -f p2.mp4
printf "file p1.mp4\nfile p2.mp4\n" > list.txt
ffmpeg -y -loglevel error -f concat -i list.txt -c copy video.mp4
python3 "$ROOT/engine/sfx.py" events.json sound.wav
ffmpeg -y -loglevel error -i video.mp4 -i sound.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
echo "built $OUT ($FRAMES frames)"
