"""Make 4:5 carousel slides (1080x1350 JPEG) from a rendered 1080x1920 reel.

usage: python3 engine/carousel_from_reel.py <reel.mp4> <out_dir> <t1> <t2> ... (2-10 times in seconds)

Each slide is the top 1500 px of the frame at time t (hook card + notebook; the bottom 420 px is mostly
Instagram's empty UI zone), padded left/right with the paper colour to 4:5 and scaled to 1080x1350.
Pick times where the writing is complete: hook card (~1.5 s), the diagram, the worked steps, the
answer line, the tips page. Writes 1.jpg ... n.jpg and prints their paths.
"""
import os, subprocess, sys, tempfile
from PIL import Image


def main():
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    mp4, out = sys.argv[1], sys.argv[2]
    times = [float(t) for t in sys.argv[3:]]
    if not 2 <= len(times) <= 10:
        sys.exit("need 2-10 times")
    os.makedirs(out, exist_ok=True)
    paths = []
    with tempfile.TemporaryDirectory() as td:
        for i, t in enumerate(times, 1):
            png = os.path.join(td, f"{i}.png")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", mp4,
                            "-frames:v", "1", png], check=True)
            im = Image.open(png).convert("RGB")
            w, h = im.size
            top = im.crop((0, 0, w, min(h, 1500)))
            paper = im.getpixel((w // 2, h - 60))  # empty paper in the bottom zone
            W = round(top.height * 4 / 5)
            page = Image.new("RGB", (W, top.height), paper)
            page.paste(top, ((W - w) // 2, 0))
            page = page.resize((1080, 1350), Image.LANCZOS)
            p = os.path.join(out, f"{i}.jpg")
            page.save(p, "JPEG", quality=90)
            paths.append(p)
    print("\n".join(paths))


if __name__ == "__main__":
    main()
