"""Season tracker: what anime is airing now, what is trending, and when the next episodes drop.

Data: AniList public GraphQL API (no account or key). Numbers are exactly what AniList returned at run time.

usage:
  python airing.py [--limit 20] [--out airing.md]          trending shows airing right now
  python airing.py --search "steel ball run"                one show: next episode, countdown, where it streams
"""
import argparse, json, sys, time, urllib.request
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import common  # noqa: F401  (UTF-8 console)

API = "https://graphql.anilist.co"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) anime-clip-desk/1.0"  # AniList answers 403 to blank user agents
FIELDS = """id title { romaji english } siteUrl episodes popularity trending averageScore season seasonYear
  nextAiringEpisode { episode airingAt timeUntilAiring }
  externalLinks { site type } hashtag"""


def gql(query, variables):
    req = urllib.request.Request(API, data=json.dumps({"query": query, "variables": variables}).encode(),
                                 headers={"Content-Type": "application/json", "Accept": "application/json", "User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))["data"]
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:  # AniList allows about 30 requests a minute
                time.sleep(int(e.headers.get("Retry-After", "") or 60))
                continue
            sys.exit(f"AniList request failed: HTTP {e.code}")
        except Exception as e:
            sys.exit(f"AniList request failed: {e}")


def name(m):
    return m["title"]["english"] or m["title"]["romaji"]


def countdown(sec):
    if sec is None:
        return ""
    d, h = divmod(int(sec) // 3600, 24)
    return f"{d}d {h}h" if d else f"{h}h {int(sec) % 3600 // 60:02d}m"


def streams(m):
    return ", ".join(sorted({l["site"] for l in (m.get("externalLinks") or []) if l.get("type") == "STREAMING"})) or "unknown"


def row(n, m):
    nx = m.get("nextAiringEpisode") or {}
    when = datetime.fromtimestamp(nx["airingAt"]).strftime("%a %d %b %H:%M") if nx.get("airingAt") else ""
    return (f"| {n} | [{name(m)}]({m['siteUrl']}) | {m.get('trending') or 0} | {m.get('popularity') or 0:,} | "
            f"{m.get('averageScore') or ''} | {nx.get('episode', '')} | {when} | {countdown(nx.get('timeUntilAiring'))} | "
            f"{streams(m)} | {m.get('hashtag') or ''} |")


HEAD = ["| # | Show | trending | popularity | score | next ep | airs (local) | in | streams on | official hashtag |",
        "|---|---|---|---|---|---|---|---|---|---|"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--search"); ap.add_argument("--limit", type=int, default=20); ap.add_argument("--out", default="airing.md")
    a = ap.parse_args()
    stamp = time.strftime("%Y-%m-%d %H:%M")
    if a.search:
        q = f"query($s:String){{ Page(perPage:5){{ media(type:ANIME, search:$s, sort:[STATUS, POPULARITY_DESC], isAdult:false){{ status {FIELDS} }} }} }}"
        media = gql(q, {"s": a.search})["Page"]["media"]
        if not media:
            sys.exit(f"No anime found for {a.search!r}")
        md = [f"# {a.search}: AniList matches", f"Checked {stamp}.", ""] + HEAD + [row(i, m) for i, m in enumerate(media, 1)]
    else:
        q = f"query($n:Int){{ Page(perPage:$n){{ media(type:ANIME, status:RELEASING, sort:TRENDING_DESC, isAdult:false){{ {FIELDS} }} }} }}"
        media = gql(q, {"n": a.limit})["Page"]["media"]
        md = [f"# Airing now, by AniList trending", f"Checked {stamp}. Trending = recent activity on AniList, not views.", ""] + HEAD
        md += [row(i, m) for i, m in enumerate(media, 1)]
        soon = sorted((m for m in media if (m.get("nextAiringEpisode") or {}).get("timeUntilAiring") is not None),
                      key=lambda m: m["nextAiringEpisode"]["timeUntilAiring"])[:5]
        if soon:
            md += ["", "## Next drops (be first: clip the reactions within hours of the episode)", ""]
            md += [f"- {name(m)} ep {m['nextAiringEpisode']['episode']} in {countdown(m['nextAiringEpisode']['timeUntilAiring'])}" for m in soon]
    Path(a.out).write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
