"""Small upload template for @Dynam_AE (the owner's own Shorts format; see page/TEMPLATE.md).

usage: python smallpost.py jobs/<id> --pick 1 --anime "Naruto | Attack on Titan" --song "Under Your Spell (Slowed)" \
           --tags naruto attackontitan --extra narutoshippuden aot hinata mikasa \
           [--chars Naruto Kakashi Hinata Mikasa]
writes jobs/<id>/edits/clip_<n>.post.md and prints it
  --tags   1-2 show hashtags for the title (main show first); #anime #memes #shorts are added
  --extra  extra description hashtags after the fixed #meme #shorts #fyp #viral #anime + --tags
  --chars  names for the YouTube tags field (defaults to --extra words)
"""
import argparse
from pathlib import Path

SUBSCRIBE = "\n".join([
    "╔═╦╗╔╦╗╔═╦═╦╦╦╦╗╔═╗",
    "║╚╣║║║╚╣╚╣╔╣╔╣║╚╣═╣",
    "╠╗║╚╝║║╠╗║╚╣║║║║║═╣",
    "╚═╩══╩═╩═╩═╩╝╚╩═╩═╝",
    "~•~•~•~•~•~•~•~•~•~•~•~•~•~•~•~•~•~•~•~",
])
FIXED_TAGS = ["Laugh", "comedy", "fun", "dark", "humour", "funny", "memes", "funny memes", "trending", "fyp", "shorts"]
NL = "\n"


def h(words):
    out = []
    for w in words:
        w = "#" + w.lstrip("#").replace(" ", "").lower()
        if w not in out:
            out.append(w)
    return out


POOL_TAGS = ["anime memes", "anime meme", "funny anime", "anime funny moments", "anime shorts", "anime edit", "relatable memes",
             "otaku", "weeb", "anime tiktok", "memes 2026", "funny shorts", "youtube shorts", "slowed", "slowed reverb",
             "crunchyroll", "anime clips", "dank memes", "anime moments", "shorts feed"]
EXTRA_HASH = ["animememes", "funnyanime", "otaku", "weeb", "relatable", "animeedit", "slowed"]


def yt_len(tags):
    """YouTube Studio's tag counter: commas count 1, multi-word tags get 2 extra (they are quoted)."""
    return sum(len(t) for t in tags) + len(tags) - 1 + 2 * sum(" " in t for t in tags)


def build(anime, song, tags, extra=(), chars=None, pick=1, hook="", line="", more_tags=()):
    """Return the post.md text for the small template.
    hook: words before the title hashtags; line: 1-2 keyword sentences on top of the description;
    more_tags: extra YouTube tags; the generic pool then fills the tag box up to ~500 chars."""
    tags, extra = list(tags), list(extra)
    title_tags = h(tags + ["anime", "memes", "shorts"])
    title = (hook.strip() + " " if hook else "") + " ".join(title_tags)
    while len(title) > 100 and len(title_tags) > 3:
        title_tags.pop(-3)  # keep #memes #shorts
        title = (hook.strip() + " " if hook else "") + " ".join(title_tags)
    desc_tags = " ".join(h(["meme", "shorts", "fyp", "viral", "anime"] + tags + extra + EXTRA_HASH))
    head = [line, ""] if line else []
    desc = NL.join(head + [f"Song: {song}", f"Anime: {anime}", "", SUBSCRIBE, desc_tags])
    shows = [s.strip() for s in anime.split("|")]
    names = list(chars) if chars is not None else [w.title() for w in extra]
    out, seen = [], set()
    for t in shows + names + list(more_tags) + FIXED_TAGS + POOL_TAGS:
        if t.lower() not in seen and yt_len(out + [t]) <= 495:
            seen.add(t.lower())
            out.append(t)
    tag_line = ", ".join(out)
    fence = "```"
    return NL.join([
        f"# Upload: clip_{pick}", "",
        "**Title**", fence, title, fence, "",
        "**Description**", fence, desc, fence, "",
        f"**Tags** ({yt_len(out)}/500 in YouTube)", fence, tag_line, fence, "",
        "**Settings:** Made for kids: No · Altered content: No · Category: Comedy · Comments: on", "",
    ])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("job")
    ap.add_argument("--pick", type=int, default=1)
    ap.add_argument("--anime", required=True, help='e.g. "Naruto | Attack on Titan"')
    ap.add_argument("--song", required=True, help='e.g. "starly (Ultra Slowed)"')
    ap.add_argument("--tags", nargs="+", required=True)
    ap.add_argument("--extra", nargs="*", default=[])
    ap.add_argument("--chars", nargs="*")
    a = ap.parse_args()
    md = build(a.anime, a.song, a.tags, a.extra, a.chars, a.pick)
    out = Path(a.job) / "edits" / f"clip_{a.pick}.post.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8")
    print(md)
    print(f"saved {out}")


if __name__ == "__main__":
    main()
