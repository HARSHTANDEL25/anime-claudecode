"""Poster (cover / thumbnail) for a finished clip: 1080x1920 JPG with big two-line text.

Grabs the frame at the loudest moment of the clip (the reaction peak) unless --at is given,
darkens the bottom quarter (hides burned captions) and writes the poster text there.
Text: line 1 yellow, line 2 white, Arial Black with a thick black outline. Emojis are dropped (fonts can't draw them).

usage: python poster.py jobs/<id> --pick 4 --text "THIS EPISODE|BROKE HER" [--at 12.5] [--shade-top 1450] [--text-y 1700] [--out file.jpg]
       ("|" splits the lines; without it the text is wrapped at about 14 characters)
writes jobs/<id>/edits/clip_<n>.poster.jpg (and a 1280x720 clip_<n>.thumb.jpg for long-form / community posts)
"""
import argparse, re, subprocess, sys, tempfile, textwrap
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from common import tool

FONTS = ["C:/Windows/Fonts/ariblk.ttf", "/Library/Fonts/Arial Black.ttf", "/System/Library/Fonts/Supplemental/Arial Black.ttf",
         "/usr/share/fonts/truetype/msttcorefonts/Arial_Black.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]


def font():
    for f in FONTS:
        if Path(f).exists():
            return f.replace(":", "\\:") if re.match(r"[A-Za-z]:", f) else f
    sys.exit("no bold font found; install Arial Black or DejaVu Sans")


def loudest(clip):
    raw = subprocess.run([tool("ffmpeg"), "-v", "error", "-i", str(clip), "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32)
    if a.size < 8000:
        return 0.5
    win = 4000  # 0.5 s windows
    rms = np.sqrt(np.convolve(a ** 2, np.ones(win) / win, mode="valid")[::800])
    i = int(np.argmax(rms[: max(1, len(rms) - 10)]))  # skip the last second
    return i * 800 / 8000 + 0.25


def lines(text):
    text = re.sub(r"[^\w\s|'!?.,:&-]", "", text).strip().upper()
    parts = [p.strip() for p in text.split("|")] if "|" in text else textwrap.wrap(text, 14)
    return [p for p in parts if p][:3]


def esc(p):
    return str(p).replace("\\", "/").replace(":", "\\:")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("job"); ap.add_argument("--pick", type=int, required=True)
    ap.add_argument("--text", required=True); ap.add_argument("--at", type=float); ap.add_argument("--out")
    ap.add_argument("--shade-top", type=int, default=1450, help="y where the dark band starts")
    ap.add_argument("--text-y", type=int, default=1700, help="centre y of the text block; blur layout: --text-y 1500 --shade-top 1360 covers its captions")
    a = ap.parse_args()
    clip = Path(a.job) / "edits" / f"clip_{a.pick}.mp4"
    if not clip.exists():
        sys.exit(f"missing {clip}; cut it first")
    t = a.at if a.at is not None else loudest(clip)
    out = Path(a.out) if a.out else clip.with_suffix(".poster.jpg")
    ls = lines(a.text)
    fs = 150 if max(len(l) for l in ls) <= 10 else 118
    tmp = Path(tempfile.mkdtemp())
    draws = []
    y0 = a.text_y - (len(ls) - 1) * (fs + 20) // 2 - fs // 2
    for k, l in enumerate(ls):
        f = tmp / f"l{k}.txt"
        f.write_text(l, encoding="utf-8")
        col = "0xFFE500" if k == 0 else "white"
        draws.append(f"drawtext=fontfile='{font()}':textfile='{esc(f)}':fontsize={fs}:fontcolor={col}:"
                     f"borderw=12:bordercolor=black:shadowx=6:shadowy=6:shadowcolor=black@0.6:"
                     f"x=(w-text_w)/2:y={y0 + k * (fs + 20)}")
    shade = f"drawbox=x=0:y={a.shade_top}:w=iw:h={1920 - a.shade_top}:color=black@0.55:t=fill"
    vf = ",".join(["scale=1080:1920", shade] + draws)
    subprocess.run([tool("ffmpeg"), "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(clip), "-frames:v", "1",
                    "-vf", vf, "-q:v", "2", str(out)], check=True)
    thumb = out.with_name(out.name.replace(".poster.jpg", ".thumb.jpg"))
    # 1280x720: poster centred over a blurred copy of itself
    subprocess.run([tool("ffmpeg"), "-v", "error", "-y", "-i", str(out), "-filter_complex",
                    "[0]split[a][b];[a]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,boxblur=30:2[bg];"
                    "[b]scale=-2:720[fg];[bg][fg]overlay=(W-w)/2:0", "-q:v", "2", str(thumb)], check=True)
    print(f"poster at {t:.2f}s -> {out}\nthumb -> {thumb}")


if __name__ == "__main__":
    main()
