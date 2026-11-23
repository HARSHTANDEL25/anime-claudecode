---
name: trend-radar
description: Rank recent anime videos (episode reactions, PVs, explained videos) by views per hour to see what is trending now. Use when the user asks what is hot, what to clip today, or wants fresh source videos for a show or episode.
---

# Trend radar

Run:

`python "${CLAUDE_PLUGIN_ROOT}/scripts/trends.py" --query "steel ball run episode 10 reaction" --hours 24 --limit 30`

Good queries: "<show> episode <n> reaction", "<show> reaction", "<show> trailer", "<show> season 2 PV", a reactor's name. The default query is `CLIP_TOPIC` (or "anime"). Widen `--hours` to 48 or 72 the day after an episode.

Then:

1. Show the top 10 as a short table: title, channel, views, views per hour, age, link.
2. Pick 3 that fit the page's lane. Prefer reactors who run a clipping campaign or allow sharing, and official channels for PVs.
3. Drop and flag: raws or leaks, full episode re-uploads, pirate channels, "watch free" titles.
4. Offer the next step for the picks: `moment-finder <url> --top 8`.

If the script errors, show the last error line and fix the cause (missing yt-dlp, network). Do not invent a list.
