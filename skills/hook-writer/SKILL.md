---
name: hook-writer
description: Write on-screen hooks, titles and post text for anime clips. Use whenever a clip needs a hook, a title or a caption opener, or when the user asks for hook options.
---

# Hook writer

Write 3 options per clip. Sentence case. Short: 3 to 9 words fit the hook box.

## What works

- Reactor + reaction: "She was NOT ready for this episode"
- Emotion: "This episode broke every reactor"
- Situation without the spoiler: "When Dio's backstory finally hits"
- Number promise: "3 details you missed in episode 10"
- Question: "Did anyone see this coming?"
- Naming the reactor when they are known: "Even [name] couldn't hold it together"

## Reaction titles (reaction-clips layout)

The title sits on the seam between face and episode for the whole clip. Formula: reactor name + reaction verb + what they reacted to (without the twist), with CAPS on 2 or 3 key words.

- "Steph LOST IT at Dio's backstory"
- "This reactor was NOT READY for episode 10"
- "First time watching Steel Ball Run" (outlined style: short, 3 to 6 words)

Describe what happens on screen. Never put words in the reactor's mouth: no quotes they did not say, no made-up opinions. Emojis optional, at most 2 (😭 💀 🔥 work for anime).

## Spoilers (the anime rule)

- For 7 days after an episode airs: never name the twist, the death, the reveal or the new power in the hook, title, thumbnail or first frame. Point at the emotion instead ("this scene broke her").
- Label the caption "SPOILERS ep N".
- Nothing past the latest aired episode (manga spoilers), ever, unless the human approves an explained post with a clear label.

## Post title, description and tags (Shorts SEO)

- **YouTube title:** start with what people search (show name + episode or reactor), then what happened, under about 60 characters. "Steel Ball Run ep 10 reaction: she's in tears 😭". Check searches with YouTube autocomplete (`https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=<term>`).
- **Description line 1:** repeat the keyword in a sentence. Line 2: credit and any campaign text. Line 3: "SPOILERS ep N" when needed.
- **Hashtags:** 3 to 5 specific ones, show first (#SteelBallRun #JoJo #JJBA #AnimeReaction #Shorts). Use the official hashtag from `season-tracker` where it fits. Never #viral, #fyp or #trending.
- **X:** hook line first, no hashtags or 1, credit line.
- Campaign rules (required hashtags, caption text) always win over these.

## Post pack (required for EVERY short)

Every finished clip ships with a post pack saved next to it as `jobs/<id>/edits/clip_<n>.post.md`. No clip goes to the human without one.

1. **Research first.** Pull live search terms for the show + episode + "reaction" from YouTube autocomplete (`https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=<term>`), try 3 to 5 seed terms (show name, show + "ep N", show + "reaction", reactor name, franchise name). Use the official hashtag from `season-tracker`. Note in the pack which terms came from autocomplete.
2. **Trending title** (3 options, mark the pick): searched keyword first, then the emotion, under 60 characters, at most 1 emoji, no spoiler.
3. **Short description** (1 to 2 lines, for TikTok / Reels / X): hook line + credit.
4. **Long description** (YouTube Shorts, 80 to 150 words): line 1 repeats the main keyword in a sentence; then 2 to 3 sentences naturally using long-tail search phrases from step 1 (e.g. "steel ball run episode 10 reaction", "jojo part 7 anime reaction"); credit line with the reactor's channel link; "SPOILERS ep N" when needed; campaign text if any.
5. **Long-tail keywords:** 8 to 12 multi-word search phrases from step 1.
6. **Tags** (YouTube tags field): 15 to 25 comma-separated, under 500 characters total, mix of broad (anime reaction), show (steel ball run), franchise (jojo), episode (steel ball run episode 10) and reactor name.
7. **Hashtags** per platform: YouTube 3 to 5 (show first, #Shorts last), TikTok 4 to 6, Instagram 5 to 8, X 0 to 1. Never #viral, #fyp, #trending.
8. **Poster (cover):** `python "${CLAUDE_PLUGIN_ROOT}/scripts/poster.py" jobs/<id> --pick <n> --text "LINE ONE|LINE TWO"` writes `clip_<n>.poster.jpg` (1080x1920 Shorts cover) and `clip_<n>.thumb.jpg` (1280x720). 2 to 5 words per line, emotion not spoiler. Use `--at <sec>` for the best face; for the blur layout add `--shade-top 1360 --text-y 1530` so the text covers the burned caption. Look at the poster before handing it over.
9. **Upload block:** add a "Upload to <channel>" section with the video, poster files, the channel-style title, description, tags, settings and a pinned credit comment. Follow the channel's title style (check its recent Shorts with `yt-dlp --flat-playlist`).
10. Same spoiler, credit and "never official" rules as above apply to every field.

## What does not work

- Bare labels: "Anime clip", "Reaction moment"
- "Wait for it", "You won't believe this", "Watch till the end"
- Spoiler hooks: they get reported, muted and they kill the comments

## Rules

1. The clip must deliver the hook. No clickbait.
2. No spoilers in hooks (see above).
3. Never imply the page is the studio, the publisher or a streaming service. Never write "official" for fan content.
4. Use the show name people search. One emoji at most in hooks.
5. Do not reuse the same hook within a week. Check `log.md`.
6. Facts in the hook must be true. Episode numbers must match the source.

Return the 3 options and mark your pick.
