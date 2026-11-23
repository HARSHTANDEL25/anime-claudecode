---
name: playbook
description: Run the daily anime clip page routine from the full playbook. Use when the user says "daily routine", "what do I do today", "run the page", asks about the 7-day kickoff, episode day, content pillars, posting slots, or safety rules.
---

# Playbook

1. Read `${CLAUDE_PLUGIN_ROOT}/skills/playbook/references/playbook.md`. If the page folder has its own `playbook.md`, read that one instead (it is the customized copy).
2. If the page folder does not exist, run the `setup` skill first.
3. Find where the page is: the kickoff day (section 17), an episode day (section 10) or a normal day (section 9). Check `log.md`, `scoreboard.csv` and `airing.md`.
4. Run the day:
   - `season-tracker` first: what aired, what drops today.
   - Official sources next (section 5). Record each verified fact with its link in `facts.md`.
   - Find material: `trend-radar`, `stream-finder`, `campaign-finder`.
   - Cut clips: `moment-finder`, then `clip-cutter` or `reaction-clips`, with hooks from `hook-writer`.
   - Gate every clip with `rule-check`.
   - Log and learn with `learning-loop`.
5. Send the human ONE message with the exact caption, media path and credit for each post. They reply "yes" to approve. They post it themselves or schedule it. Never auto-upload.
6. End the day with the short report (section 16).

Hard rules: no leaks or raws, no piracy or "watch free" links, no full episodes, no spoilers in hooks or titles for 7 days after an episode, no invented facts or numbers, credit every creator, never imply the page is official, no earnings promises. Anything outside the normal mix needs the human's yes first.
