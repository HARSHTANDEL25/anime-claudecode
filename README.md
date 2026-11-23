<div align="center">

<h1 align="center">anime-claudecode</h1>

<p align="center"><b>The episode just dropped. Your clip is already cut.</b></p>

<p align="center">Claude Code tracks what anime is airing, finds the reaction videos and watch-alongs blowing up right now, picks the moments where the reactor loses it and hands you a ready-to-post vertical clip. Campaigns pay per 1,000 views. You just hit post.</p>

<p align="center"><img src="https://img.shields.io/badge/Claude_Code-plugin-e8457f" alt="Claude Code: plugin"> <img src="https://img.shields.io/badge/skills-15-e8457f" alt="skills: 15"> <img src="https://img.shields.io/badge/clips-1080x1920-e8457f" alt="clips: 1080x1920"> <img src="https://img.shields.io/badge/languages-5-e8457f" alt="languages: 5"> <img src="https://img.shields.io/badge/license-MIT-e8457f" alt="license: MIT"></p>
<p align="center"><sub>Unofficial fan project. Not affiliated with any studio, streaming service, reactor or Anthropic.</sub></p>
<p align="center"><a href="#first-run-paste-this-into-claude-code">Quick start</a> · <a href="#two-ways-to-make-money">Make money</a> · <a href="#whats-inside">Skills</a> · <a href="#the-rules-that-make-clips-win">Clip rules</a> · <a href="#run-the-scripts-yourself">Scripts</a></p>

</div>

```
/plugin marketplace add Bodila51/anime-claudecode
/plugin install anime-claudecode@anime-claudecode
```

Two lines in Claude Code. In 10 minutes you have: the tools installed, your page folder, this season's airing schedule, today's trending reactions, the best moments picked and your first vertical clips ready to post.

## First run: paste this into Claude Code

```
Use anime-claudecode. Set up my anime clip page, ask me your 4 questions in one message,
then do everything after one "yes": show what's airing and trending this season, find live
clipping campaigns, show today's trending reaction videos and live watch-alongs, find the
best moments in the top one, cut my first 3 clips with hooks, check them against the
campaign rules, and tell me what to post where.
```

## Two ways to make money

**1. Paid clipping campaigns (fastest).** Reactors, streamers and brands pay clippers per 1,000 views on approved clips. On Whop Content Rewards around $1 per 1K views is common; every campaign shows its own rate, budget left and rules. `campaign-finder` reads them live and never guesses a number. You read the rules, clip only that creator, post, submit the link.

**2. Your own faceless anime page (bigger, slower).** The built-in playbook runs it: daily content mix, credit rules, caption templates, the episode-day "be first" plan and a learning loop. Platforms don't pay for reposted clips, so the page grows on speed, explained posts and credited reaction clips, then earns through campaigns and partnerships.

No income is promised. Your result depends on speed, picks and hooks, and the scoreboard shows what works.

## The rules that make clips win

- Hook in the first second. Say why to keep watching ("she was NOT ready for this episode").
- 7 to 40 seconds. Cut dead air at the start, end on the payoff.
- Big captions in the safe area. Most people watch muted.
- Make it yours: hook, title, commentary. Never a plain re-upload. Credit the reactor in your post.
- Reaction over raw footage: the face is the content. Keep episode footage short and let the reaction carry the clip.
- Episode day: `season-tracker` tells you when the next episode drops. Clip the first reactions, post to X first, then Reels, TikTok and Shorts, every 1 to 2 hours for 48 hours.
- Spoilers go in the title only when the show's fans expect them. Tag them when in doubt.
- Every repeated question in your comments becomes an EXPLAINED post.
- One test per day. No verdict before 24 hours, prefer the 72 h numbers.

## What's inside

| Skill | What you get |
|---|---|
| `setup` | Installs ffmpeg, yt-dlp and faster-whisper, asks 4 questions, builds your page folder |
| `season-tracker` | What's airing and trending right now and exactly when the next episodes drop, from AniList (no key) |
| `campaign-finder` | Live anime and reaction campaigns on Whop Content Rewards and Clip: rate per 1K views, budget left, rules, link |
| `trend-radar` | Episode reactions, PVs and explained videos ranked by views per hour |
| `stream-finder` | Live watch-alongs and reaction streams on YouTube and Twitch, ranked by viewers |
| `moment-finder` | Best 15 to 40 s moments, scored by loudness spikes, hype words, YouTube "most replayed" and chat spikes |
| `live-mode` | Records a live watch-along and cuts a clip every time chat explodes |
| `reaction-clips` | Reaction clips like the viral ones: the reactor's face on top, the episode below, a big title on the seam. Finds the webcam by itself |
| `clip-cutter` | 1080x1920 clip: word-by-word captions, hook box, -14 LUFS. Fill, blurred background, facecam or reaction layout |
| `hook-writer` | Hook, title and post-text options per clip |
| `rule-check` | Length, format, hashtags, campaign rules and banned content checked before you post |
| `multilang` | One clip in 5 languages: translated word-by-word captions and hook in ES, PT, DE, RU, optional stock-voice hook |
| `questions-to-posts` | Pulls repeated questions from anime subreddits and your comments, turns the answered ones into EXPLAINED posts |
| `playbook` | Your full daily routine, 7-day kickoff and episode-day plan |
| `learning-loop` | Scoreboard, one test per day, payouts from real numbers only |

Nothing is uploaded automatically. You approve every post.

## Hard rules

No leaked episodes, no full-episode or "watch free" posts, no piracy links, no fake news or fake release dates, never pretends to be a studio, streaming service or the reactor. Every fact needs an official source.

## Run the scripts yourself

Run from your page folder: jobs are written to `./jobs` (or set `CLIP_DESK_HOME`).

```
pip install -r requirements.txt
python scripts/airing.py --limit 20
python scripts/trends.py --query "steel ball run reaction" --hours 24
python scripts/streams.py --query "steel ball run"
python scripts/moments.py "https://www.youtube.com/watch?v=..." --top 8
python scripts/cut.py jobs/<id> --pick 2 --layout react --title "She LOST IT at this scene"
python scripts/poster.py jobs/<id> --pick 2 --text "SHE LOST IT|AT EP 10"
python scripts/check.py jobs/<id>/edits/clip_2.mp4 --campaign campaigns.md
python scripts/translate.py jobs/<id> --pick 2 --langs es,pt,de,ru
python scripts/live.py "https://www.youtube.com/watch?v=<live>" --minutes 60
```

Windows, macOS or Linux, Python 3.10+. An NVIDIA GPU makes transcription faster; on the CPU a 20-minute video takes about 8 minutes.

MIT license.
