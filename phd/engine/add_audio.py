#!/usr/bin/env python3
"""Add the background audio to an existing reel that lacks it.
Usage: python3 phd/engine/add_audio.py docs/phd/videos/<file>.mp4  -> writes <file>-a.mp4 next to it and prints its path
(a new file name, so GitHub Pages and Instagram never fetch a cached silent copy)."""
import sys, os, shutil, subprocess, json
sys.path.insert(0, os.path.dirname(__file__))
from build import add_audio
src = sys.argv[1]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
dst = src[:-4] + "-a.mp4"
silent = os.path.join(os.path.dirname(src), "_silent.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-map", "0:v", "-c", "copy", silent], check=True)
add_audio(silent, dur); shutil.move(silent, dst)
print(json.dumps({"ok": True, "video": dst}))
