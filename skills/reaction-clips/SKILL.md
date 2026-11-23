---
name: reaction-clips
description: Make anime reaction clips like the viral ones: the reactor's face on top, the episode below, a big title on the seam. Works on YouTube reaction videos and Twitch watch-alongs. Use when the user wants reaction clips, "face on top" clips, Twitch clips, or asks who is reacting to a show right now.
---

# Reaction clips

Face on top, episode below, a big title on the seam. The format of most viral anime reaction Shorts.

## 1. Find the reactor (no Twitch account or key needed)

- Fresh uploads: `python "${CLAUDE_PLUGIN_ROOT}/scripts/trends.py" --query "<show> episode <n> reaction" --hours 24` ranks reaction videos by views per hour.
- Live: `python "${CLAUDE_PLUGIN_ROOT}/scripts/streams.py" --query "<show>"` lists live YouTube and Twitch reactions, ranked by viewers.

Pick a reactor who runs a clipping campaign (check `campaigns.md`), or one whose clips you have permission to post.

## 2. Get the moment

- Live: `python "${CLAUDE_PLUGIN_ROOT}/scripts/live.py" https://twitch.tv/<login> --minutes 60` records the stream, reads chat anonymously and cuts a clip every time chat explodes.
- After the fact: `CLIP_LANG=en python "${CLAUDE_PLUGIN_ROOT}/scripts/moments.py" <video or VOD URL> --top 8` scores it and writes `candidates.md`.

## 3. Cut the reaction clip

```
python "${CLAUDE_PLUGIN_ROOT}/scripts/cut.py" jobs/<id> --pick 1 --layout react --cam auto \
  --title "Steph LOST IT at Dio's backstory" --title-style box --captions bubble
```

- `--cam auto` finds the reactor's webcam (face detection plus the webcam frame around it). If it finds no separate cam box (the reactor fills the frame, or the episode is hidden), it stops and says so: use `clip-cutter --layout blur` or `fill` instead. If the crop is wrong, pass `--cam x:y:w:h` fractions.
- `--title-style box`: white band with bold black text on the seam. `outline`: white text with a black outline, for short titles.
- `--captions bubble`: speech bubble. `word`: word-by-word captions. `none`: title only.
- Write the title with `hook-writer` (reaction titles and spoiler sections).

## Rules

- Clip a reactor only inside their campaign or with permission. Credit them in the post caption, not on the video.
- Titles describe what happened. Never invent a quote or an opinion.
- No spoiler in the title for 7 days after the episode airs. Caption: "SPOILERS ep N".
- The reaction is the content: keep episode-only stretches short. Run `rule-check` before posting.
