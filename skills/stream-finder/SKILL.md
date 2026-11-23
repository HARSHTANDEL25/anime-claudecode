---
name: stream-finder
description: Find live anime watch-alongs and reaction streams on YouTube and Twitch, ranked by concurrent viewers. Use when the user asks who is reacting live right now, wants live moments to clip, or before live-mode.
---

# Stream finder

Run:

`python "${CLAUDE_PLUGIN_ROOT}/scripts/streams.py" --query "steel ball run"`

Twitch anime reactions mostly run in Just Chatting, so Twitch rows are kept only when the stream title mentions the query. Use `--twitch-category "<name>"` to scan another category.

Then:

1. Show the top 10 live streams: platform, channel, title, concurrent viewers, link.
2. Skip streams that restream full episodes with no reaction, raws or leaks. Say why in one line.
3. Recommend 1 to 3 streams. Prefer reactors who run a clipping campaign or allow sharing.
4. Offer the next step: `live-mode <url> --minutes 60` to record and clip chat spikes, or `moment-finder` on the finished VOD.

Viewer counts are what the script returns at that moment. Do not guess or round them up.
