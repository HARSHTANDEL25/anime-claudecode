---
name: moment-finder
description: Find the best clip moments in an anime reaction video, watch-along VOD, PV or local file. Use when the user gives a YouTube or Twitch URL or video file and wants highlights, "find the moments", or candidates to cut.
---

# Moment finder

Run (set `CLIP_LANG=en` for English reactors; auto-detect can pick Japanese from the episode audio):

`python "${CLAUDE_PLUGIN_ROOT}/scripts/moments.py" <url-or-file> --top 8`

It writes `jobs/<id>/candidates.md`. Signals: transcript with word timestamps (faster-whisper), loudness spikes (screams, gasps), hype words, the YouTube "most replayed" heatmap and live-chat spikes, when available. A missing signal is skipped, not faked.

Then:

1. Read `jobs/<id>/candidates.md` and show each candidate: number, start-end, length, why it scored, transcript line.
2. Mark spoilers: anything that reveals a twist, a death or a reveal from an episode aired in the last 7 days. These can still be cut, but the hook must not spoil it and the caption needs "SPOILERS ep N".
3. Prefer moments where the reactor's reaction is the content. Drop long stretches of pure episode footage, nudity, and anything that looks like a raw or leak.
4. Recommend the best 3 and say what hook angle each suggests.
5. Next step: `clip-cutter` with `--pick <n>`, or `reaction-clips` for reactor-on-top.

Record the source link and creator in `media/raw` notes. Credit the creator in the post caption.
