"""Meme Short in the @Dynam_AE format: still anime panel(s) on a black 9:16 canvas + ~6 s of a slowed song.

Matches the owner's best Shorts (page/TEMPLATE.md): 1-3 stacked frames, optional white top text,
big Impact caption on a panel, gentle push-in zoom, slowed audio. Writes the small-template post too.

single:  python meme.py --name uchihas --panel jobs/<id>@45.2 --panel jobs/<id>@51:"UCHIHAS" \
             --top "when the plan works first try" --song "yt:under your spell slowed" \
             --anime Naruto --song-name "Under Your Spell (Slowed)" --tags naruto --extra narutoshippuden itachi
batch:   python meme.py --batch memes.json       (list of objects with the same keys, see page/TEMPLATE.md)

panel:   <video-file | jobs/<id> | image>@<seconds>[:"CAPTION"]  (jobs/<id> uses its source.mp4)
song:    a file, a YouTube URL or "yt:<search words>" (downloaded once into ./songs)
output:  jobs/memes/<name>/edits/clip_1.mp4 (+ clip_1.post.md, clip_1.still.png)
"""
import argparse, json, re, subprocess, sys, tempfile, textwrap, wave
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, JOBS, ffprobe, is_url, run, tool, ytdlp_base
import smallpost

W, H, FPS = 1080, 1920, 30
IMPACT = "C\\:/Windows/Fonts/impact.ttf" if Path("C:/Windows/Fonts/impact.ttf").exists() else "DejaVuSans-Bold.ttf"
TOPFONT = "C\\:/Windows/Fonts/ariblk.ttf" if Path("C:/Windows/Fonts/ariblk.ttf").exists() else IMPACT
SONGS = ROOT / "songs"


def ff(args, cwd=None):
    r = subprocess.run([tool("ffmpeg"), "-v", "error", "-y", *map(str, args)], cwd=cwd, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode:
        sys.exit(f"ffmpeg failed: {r.stderr[-1500:]}")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:50] or "song"


def get_song(spec):
    if Path(spec).exists():
        return Path(spec)
    SONGS.mkdir(exist_ok=True)
    query = spec[3:].strip() if spec.startswith("yt:") else spec
    out = SONGS / f"{slug(query if not is_url(query) else query.split('=')[-1])}.m4a"
    if not out.exists():
        target = query if is_url(query) else f"ytsearch1:{query}"
        print(f"downloading song: {target}")
        run(ytdlp_base() + ["-f", "ba[ext=m4a]/ba", "-x", "--audio-format", "m4a", "--match-filter", "duration < 600",
                            "-o", str(out.with_suffix(".%(ext)s")), target])
    return out


def loudest_start(song, secs, slow):
    """Start (in original-song seconds) of the loudest window: usually the drop/chorus."""
    raw = subprocess.run([tool("ffmpeg"), "-v", "error", "-i", str(song), "-ac", "1", "-ar", "4000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32)
    if len(a) < 4000 * 4:
        return 0.0
    rms = np.sqrt((a[: len(a) // 4000 * 4000].reshape(-1, 4000) ** 2).mean(1))  # per second
    win = max(1, int(round(secs * slow)))
    score = np.convolve(rms, np.ones(win), "valid")
    lo = min(len(score) - 1, 10)  # skip intros
    hi = max(lo + 1, int(len(score) * 0.85))
    return float(lo + int(np.argmax(score[lo:hi])))


def parse_panel(p):
    if isinstance(p, dict):
        return p["src"], float(p.get("t", 0)), p.get("caption", ""), p.get("crop")
    m = re.match(r"^(.*)@([\d.]+)(?::(.*))?$", p)
    if not m:
        sys.exit(f"bad --panel {p!r}: use SRC@SECONDS[:CAPTION]")
    return m.group(1), float(m.group(2)), (m.group(3) or "").strip('"'), None


def resolve_src(src):
    p = Path(src)
    if not p.is_absolute() and not p.exists():
        p = ROOT / src
    if p.is_dir():
        p = p / "source.mp4"
    if not p.exists():
        sys.exit(f"panel source not found: {src}")
    return p.resolve()


def make(cfg):
    name = slug(cfg["name"])
    out_dir = JOBS / "memes" / name / "edits"
    out_dir.mkdir(parents=True, exist_ok=True)
    secs = float(cfg.get("secs", 6))
    slow = float(cfg.get("slow", 1.0))
    zoom = float(cfg.get("zoom", 0.04))
    top = cfg.get("top", "")
    panels = [parse_panel(p) for p in cfg["panels"]]
    if len(panels) == 1 and not panels[0][3] and cfg.get("square", True):
        panels = [(panels[0][0], panels[0][1], panels[0][2], "ih:ih")]  # 16:9 -> centred 1:1

    with tempfile.TemporaryDirectory() as tmp:  # ffmpeg runs here so textfile/png paths stay relative
        tmp = Path(tmp)
        heights = []
        for i, (src, t, cap, crop) in enumerate(panels):
            vf = (f"crop={crop}," if crop else "") + f"scale={W}:-2"
            ff(["-ss", t, "-i", resolve_src(src), "-frames:v", "1", "-vf", vf, f"p{i}.png"], cwd=tmp)
            heights.append(ffprobe(tmp / f"p{i}.png")["streams"][0]["height"])

        top_lines = textwrap.wrap(top, 22) if top else []
        top_h = len(top_lines) * 92 + (40 if top_lines else 0)
        avail = H - top_h - 120
        f = min(1.0, avail / sum(heights))
        pw = int(W * f) // 2 * 2
        ph = [int(h * f) // 2 * 2 for h in heights]
        y0 = (H - top_h - sum(ph)) // 2 + top_h

        inputs, chain = ["-f", "lavfi", "-i", f"color=black:s={W}x{H}:d=1"], []
        last = "0:v"
        y = y0
        for i, h in enumerate(ph):
            inputs += ["-i", f"p{i}.png"]
            chain.append(f"[{i + 1}:v]scale={pw}:{h}[s{i}]")
            chain.append(f"[{last}][s{i}]overlay={(W - pw) // 2}:{y}[o{i}]")
            last = f"o{i}"
            cap = panels[i][2]
            if cap:
                (tmp / f"c{i}.txt").write_text(cap.upper(), encoding="utf-8")
                size = 110 if len(cap) <= 10 else 84
                chain.append(f"[{last}]drawtext=fontfile='{IMPACT}':textfile=c{i}.txt:fontsize={size}:fontcolor=white:"
                             f"borderw=7:bordercolor=black:x=(w-text_w)/2:y={y + h}-text_h-36[t{i}]")
                last = f"t{i}"
            y += h
        for j, line in enumerate(top_lines):
            (tmp / f"top{j}.txt").write_text(line, encoding="utf-8")
            ty = y0 - top_h + 10 + j * 92
            chain.append(f"[{last}]drawtext=fontfile='{TOPFONT}':textfile=top{j}.txt:fontsize=66:fontcolor=white:"
                         f"x=(w-text_w)/2:y={ty}[l{j}]")
            last = f"l{j}"
        chain.append(f"[{last}]format=rgb24[still]")
        still = out_dir / "clip_1.still.png"
        ff([*inputs, "-filter_complex", ";".join(chain), "-map", "[still]", "-frames:v", "1", still], cwd=tmp)
    return still, out_dir, secs, slow, zoom, name


def render(cfg):
    """Default: SILENT video (the trending sound is added in the YouTube app so the Short links to that sound's page).
    Set "bake_song": true in the batch item to mix the song into the file instead (not recommended, see TEMPLATE.md)."""
    still, out_dir, secs, slow, zoom, name = make(cfg)
    frames = int(secs * FPS)
    vf = (f"scale={W * 2}:{H * 2},zoompan=z='1+{zoom}*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
          f"d={frames}:s={W}x{H}:fps={FPS},format=yuv420p")
    out = out_dir / "clip_1.mp4"
    venc = ["-t", f"{secs}", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
            "-movflags", "+faststart", out]
    if cfg.get("bake_song"):
        song = get_song(cfg["song"])
        start = cfg.get("song_start", "auto")
        start = loudest_start(song, secs, slow) if start == "auto" else float(start)
        af = (f"asetrate=44100*{slow},aresample=44100," if slow != 1 else "aresample=44100,") + \
             f"afade=t=in:d=0.15,afade=t=out:st={secs - 0.5}:d=0.5,loudnorm=I=-14:TP=-1.5"
        ff(["-loop", "1", "-framerate", str(FPS), "-i", still, "-ss", f"{start:.2f}", "-i", song,
            "-filter_complex", f"[0:v]{vf}[v];[1:a]{af}[a]", "-map", "[v]", "-map", "[a]", *venc])
        audio = f"song baked in from {start:.1f}s"
    else:
        ff(["-loop", "1", "-framerate", str(FPS), "-i", still, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
            "-filter_complex", f"[0:v]{vf}[v]", "-map", "[v]", "-map", "1:a", *venc])
        audio = f"silent: add sound \"{cfg.get('song_name', '?')}\" in the YouTube app"
    poster(cfg, still, out_dir)
    write_post(cfg, out_dir)
    print(f"{name}: {out}  ({secs:.0f}s, {audio})")
    return out


def poster(cfg, still, out_dir):
    """Own cover per Short: the meme frame with a big yellow/white 2-line title ("poster": "LINE 1|LINE 2")."""
    text = cfg.get("poster") or cfg.get("hook", cfg["name"]).split("#")[0]
    lines = [s.strip().upper() for s in (text.split("|") if "|" in text else textwrap.wrap(text, 16)[:2])]
    lines = [re.sub(r"[^\w\s'!?.,&-]", "", s).strip() for s in lines if s.strip()]
    with tempfile.TemporaryDirectory() as tmp:
        chain, last = [f"[0:v]drawbox=x=0:y=0:w={W}:h=560:color=black:t=fill[b]"], "b"  # top: never hides panel captions
        for j, line in enumerate(lines):
            (Path(tmp) / f"p{j}.txt").write_text(line, encoding="utf-8")
            color = "0xFFD400" if j == 0 else "white"
            chain.append(f"[{last}]drawtext=fontfile='{IMPACT}':textfile=p{j}.txt:fontsize=150:fontcolor={color}:"
                         f"borderw=9:bordercolor=black:x=(w-text_w)/2:y={90 + j * 175}[q{j}]")
            last = f"q{j}"
        ff(["-i", still, "-filter_complex", ";".join(chain), "-map", f"[{last}]", "-frames:v", "1", "-q:v", "3",
            out_dir / "clip_1.poster.jpg"], cwd=tmp)


def write_post(cfg, out_dir=None):
    if not cfg.get("anime"):
        return
    out_dir = out_dir or JOBS / "memes" / slug(cfg["name"]) / "edits"
    md = smallpost.build(cfg["anime"], cfg.get("song_name", cfg.get("song", "")), cfg.get("tags", []), cfg.get("extra", []),
                         cfg.get("chars"), hook=cfg.get("hook", ""), line=cfg.get("line", ""), more_tags=cfg.get("more_tags", []))
    (out_dir / "clip_1.post.md").write_text(md, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--batch")
    ap.add_argument("--posts-only", action="store_true", help="with --batch: rewrite clip_1.post.md files, no rendering")
    ap.add_argument("--name")
    ap.add_argument("--panel", action="append", default=[])
    ap.add_argument("--top", default="")
    ap.add_argument("--song")
    ap.add_argument("--song-start", default="auto")
    ap.add_argument("--slow", type=float, default=1.0, help="0.8 = slowed + lower pitch; keep 1 for songs already slowed")
    ap.add_argument("--secs", type=float, default=6)
    ap.add_argument("--zoom", type=float, default=0.04)
    ap.add_argument("--anime")
    ap.add_argument("--song-name")
    ap.add_argument("--tags", nargs="*", default=[])
    ap.add_argument("--extra", nargs="*", default=[])
    ap.add_argument("--chars", nargs="*")
    a = ap.parse_args()
    if a.batch:
        items = json.loads(Path(a.batch).read_text(encoding="utf-8"))
        for it in items:
            write_post(it) if a.posts_only else render(it)
        return
    if not (a.name and a.panel and a.song):
        ap.error("--name, --panel and --song are required (or use --batch)")
    render({"name": a.name, "panels": a.panel, "top": a.top, "song": a.song, "song_start": a.song_start, "slow": a.slow,
            "secs": a.secs, "zoom": a.zoom, "anime": a.anime, "song_name": a.song_name, "tags": a.tags, "extra": a.extra,
            "chars": a.chars})


if __name__ == "__main__":
    main()
