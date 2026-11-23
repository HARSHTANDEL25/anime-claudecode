---
name: clip-cutter
description: Cut a picked moment into a finished 1080x1920 vertical clip with word-by-word captions and a hook box. Use after moment-finder, or when the user says "cut it", "make the clip", "make it vertical".
---

# Clip cutter

Run:

`python "${CLAUDE_PLUGIN_ROOT}/scripts/cut.py" jobs/<id> --pick <n> --layout fill|blur|facecam --hook "TEXT"`

- `blur`: full video centered over a blurred copy. Default for reaction videos, where the reactor and the episode share the frame.
- `fill`: crop to fill the frame. Use when the reactor fills the frame or for a PV.
- `facecam`: reactor's camera shown with the episode. For reactor-on-top layouts with a big title use `reaction-clips` (`--layout react`).

Before running:

1. Get 3 hook options from the `hook-writer` skill and use the best one. No spoiler in the hook.

After running:

1. Output is an mp4 in `jobs/<id>/edits`. Check it is 1080x1920, the hook shows in the first 2 seconds, captions are readable. No credit text is burned into the video; the poster credits the creator in the post.
2. Run `rule-check` on it. Fix and re-cut until it passes.
3. Trim 7 to 30 seconds for most clips. End on the reaction payoff.
4. Write the post pack with `hook-writer` (trending title, short and long description, long-tail keywords, tags, hashtags per platform) to `jobs/<id>/edits/clip_<n>.post.md`. Required for every short.
5. Show the human the file and the post pack, and ask for "yes". Do not upload anything.
