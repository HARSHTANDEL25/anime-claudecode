---
name: season-tracker
description: See which anime is airing and trending right now and exactly when the next episodes drop, from AniList (no key). Use when the user asks what anime is hot, what airs this week, when the next episode of a show comes out, what show to focus the page on, or to plan episode-day posts.
---

# Season tracker

Run from the page folder:

- `python "${CLAUDE_PLUGIN_ROOT}/scripts/airing.py" --limit 20` writes `airing.md`: shows airing now ranked by AniList trending, popularity, score, next episode number, air time in local time, countdown, where it streams, and the official hashtag. Ends with the next 5 drops.
- `python "${CLAUDE_PLUGIN_ROOT}/scripts/airing.py" --search "steel ball run"` for one show.

Then:

1. Show the top 10: show, next episode, when, where it streams.
2. AniList trending is site activity, not views. Confirm with `trend-radar` on "<show> episode <n> reaction" before picking a focus show.
3. Recommend 1 to 3 shows for the page's lane and plan the episode-day slots (playbook section 10): first `trend-radar` run 3 to 8 hours after the episode is available.
4. Air times are the Japanese broadcast or AniList's tracked release. A licensed streamer (Netflix especially) can release on a different day: check the streamer's page when it matters.
5. Use the official hashtag in captions where it fits.

Numbers are what AniList returned at run time. Never round them up or invent air dates.
