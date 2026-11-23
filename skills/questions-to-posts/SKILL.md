---
name: questions-to-posts
description: Turn repeated fan questions (Reddit threads and comments on our own posts) into EXPLAINED post drafts. Use when the user asks what anime fans are asking, wants explained-post ideas, or says to turn comment questions into posts.
---

# Questions to posts

Finds the questions fans keep asking, checks whether `facts.md` answers them, and drafts EXPLAINED posts from verified facts only.

## Command

Run from the page folder (where `facts.md` lives):

```
python "${CLAUDE_PLUGIN_ROOT}/scripts/questions.py" --subs anime,StardustCrusaders --days 3 [--comments comments.txt] --out questions.md
```

- `--subs`: `anime` plus the show's subreddit (e.g. StardustCrusaders for JoJo, OnePiece, KusuriyaNoHitorigoto).
- `--comments comments.txt`: comments pasted from our own posts, one per line.
- `--facts facts.md` (default), `--ideas idea-bank.md` (default), `--top 25`, `--min-count 1`.
- Uses public Reddit JSON, 1 request per second, waits and retries on 429. If Reddit blocks it, paste comments into `comments.txt` and run again.

## What you get

- `questions.md`: clusters ranked by count then upvotes, each with `answer found in facts.md: <line>` or `UNANSWERED: needs an official source`.
- An EXPLAINED draft per answered cluster (`[QUESTION]? EXPLAINED`, numbered points).
- `idea-bank.md`: every unanswered cluster appended as a research task.

## After the run

1. Read each draft. Fix order, trim to 3 to 5 points, keep the wording true to the fact.
2. For each unanswered cluster, find an official source and add it to `facts.md` with the link, then rerun.
3. Run `rule-check` on the final text, then post.

## Rules

1. Facts from official sources (official accounts, studio, publisher, licensed streamer news) or from what the aired episodes show, logged in `facts.md`.
2. Never invent season dates, cast news or lore. No source, no point.
3. Skip clusters about leaks, raws, "where to watch free" or pirate sites.
4. Spoilers: label "SPOILERS up to ep N". Nothing past the latest aired episode without the human's yes.
5. Credit fans' clips with `🎥 @creator`. Do not quote or name Reddit users.
6. Never imply the page is official.
