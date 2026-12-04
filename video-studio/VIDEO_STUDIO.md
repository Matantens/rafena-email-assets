# Rafena Video Studio: how the daily videos are made

The **video agent** is the team member who makes Rafena's short videos. It runs every morning after the 06:40 content team, makes **2 videos a day** (one Instagram Reel, one TikTok) and puts them in Matan's app *Rafena Control* for approval. It never publishes. The hourly publisher posts a video only after Matan approves it.

Read these first, every run:
1. `STORYTELLING_PRINCIPLES.md` (Kallaway): the story rules. Every video must pass its 11-point checklist.
2. `../social-studio/ART_DIRECTION.md`: the brand look ("On the Rise"). The look of every frame follows it.
3. `../social-studio/STUDIO.md`: product truth, Rafena signature, trend-first and engagement loop. Videos follow the same rules.

Order of authority: the content rules below > STORYTELLING_PRINCIPLES.md > ART_DIRECTION.md > taste notes in `video_learning.json`.

## The two daily videos
| id | net | size | goal | rules |
|---|---|---|---|---|
| `<D>-reel` | Instagram (Reel) | 1080×1920, 12–30 s | reach non-followers (Trial Reels at first) → follow → personal guide quiz (link in bio) | product allowed (real packshots only) |
| `<D>-ttv` | TikTok | 1080×1920, 12–30 s | brand trust: advisers, 45-day support, service, transparency, lifestyle | **NEVER** CBD, oil, המפ, סיבידי, dosing or the product, in words, captions, voice or picture |

The two videos must go in **different directions** (different hook type, emotion, format), and not repeat a direction used in the last 7 days on that platform (read `posts` where isVideo == true).

## Formats (choose per video, rotate)
- **Myth vs reality**: contrast hook ("חושבים ש…? בפועל…"), 3 quick proof beats, CTA.
- **3 things / checklist**: numbered beats with a payoff teased at the start ("השלישי הכי חשוב").
- **Behind the scenes / transparency**: lab certificate, packing, the adviser chat (no real customer data, no invented people).
- **Seasonal / trend ride**: the day's Israeli moment from `trends/<D>` (holiday, weather, meme format), adapted to Rafena.
- **Question answered**: one real buyer question (from the SEO list in the trend brief) answered in 20 seconds.
- **Avatar talk** (only when Matan's avatar exists; see Voice and avatar): 1–2 videos a week.

## Script first (the story layer)
Write the script before any picture:
- **Hook ≤ 2 s** on screen + first line: opens a question by contrast. Never starts with the brand, a greeting or a logo.
- **Value signal by second 5.**
- Beats of 1.5–3.5 s, varied lengths, mostly short. One idea per beat. Every beat must earn its place (value density).
- One **target emotion** (write it in `video.emotion`).
- A setup and its payoff (anticipation), and the key point said twice (short, then simple).
- One small concrete CTA: Reel "הקישור בביו" / "שאלון של 2 דקות בביו"; TikTok "הכירו את הצוות, הקישור בפרופיל".
- Everyday Hebrew a 12-year-old understands, active voice, gender-neutral plural address.

## Pictures and footage
Per beat choose ONE source:
1. **Product stills** made with `../social-studio/studio.py` (`platform: "story"`, `logo: false`, real packshots from `products.json`, `bgColor` or a generated scene). These are the backbone of the Reel. Keep text-free: all words come from vstudio.
2. **Generated scenes** (no product, no text): ChatGPT in Matan's Chrome as STUDIO.md describes (9:16), or Higgsfield `gpt_image_2_6` 9:16. TikTok uses these and brand cards only.
3. **AI motion clip** (Higgsfield), at most ONE per day across both videos and only when the idea needs motion (a pour, a splash, a person reacting). Default model `minimax_hailuo` (6 s, 1080, about 10 credits) from a start image; `seedance_2_5` 720p (about 35 credits) only for a hero moment. Never generate a product bottle in motion: animate the scene, then cut to the real packshot still. Credit cap: 60 credits a day, 900 a month; check `balance` first and skip AI clips below 150 credits.
4. **Brand cards**: plain `bgColor` stills from studio.py with no product (TikTok, statements, CTA).

## Voice and avatar (mix them; record the choice in `video.voice`)
- **captions** (default, at least 1 of the 2 videos daily): no voice; on-screen text carries the story; music bed.
- **ai-voice**: Hebrew voice-over with Higgsfield `elevenlabs_v4` (preset voice chosen in `video_learning.json`, `voice` key). Write the VO script in natural spoken Hebrew, 2.2–2.6 words per second. Add `captions` synced to the VO. Check the VO file's length against the script (about 2.2–2.6 words per second); if it is far off, regenerate once, else fall back to captions-only. Use ai-voice only while `video_learning.json` → `voice.approved` is true (Matan approves the voice after hearing it).
- **avatar**: Matan's digital twin talking to camera. Only once `video_learning.json` has an `avatar` entry (built from Matan's own recording, with his consent). Until then never invent a presenter, never show a person as a real customer or a named adviser.
Music: Higgsfield `elevenlabs_music_v2_5`, `force_instrumental: true`, duration = video length + 2 s, style that fits the emotion (about 4–5 credits). If music can't be fetched, render without and say so in `why`.

## Fetching Higgsfield results
Higgsfield returns files on `d8j0ntlcm91z4.cloudfront.net`. Download them with `curl` in the workspace. If the download is refused by the network (403 from the proxy), do NOT work around it: drop that asset, continue with what you have (captions-only, stills), and write "חסום: הורדת קבצים מ־Higgsfield" in the post's `why` and the run summary.

## Render
`python3 vstudio.py spec.json OUT` (spec format in the file header). Text styles: `hook` (citrus box, top), `line` (ivory box, lower), `big` (giant ivory with ink outline), `cta` (citrus box), `cap` (voice captions). Keep text inside the safe zone (y 230–1440); place `pos` so text never covers the product label or a face. Logo ivory on dark/saturated backgrounds, ink on light ones.
Outputs: `<id>.mp4`, `<id>-cover.jpg`, `<id>-sheet.jpg` (one frame per second), `<id>-report.json`.

## Review board (every video, before saving)
Look at `<id>-sheet.jpg` and the cover, and read the report:
- **Story** (STORYTELLING_PRINCIPLES checklist, 11 points): hook ≤ 2 s, value by 5 s, open question at every moment, contrast, anticipation + payoff, one emotion, no fluff, simple Hebrew, rhythm, energy, one CTA. Score /10 (pass ≥ 8).
- **Look** (ART_DIRECTION): palette, energy, product big and real, type correct, logo present, one brand next to the image posts. Score /10 (pass ≥ 8).
- **Truth & tech**: real packshots only, Hebrew correct and RTL, no text cut off or outside the safe zone, duration 12–30 s, 1080×1920, audio present (or intentionally silent), file < 50 MB, compliance (below). Pass/fail.
Fail → fix and re-render once. Still failing → save it with `checks` false and explain in `why`.

## Content rules (strict, same as the image posts)
Write המפ, never קנאביס. No medical or therapeutic promises, no disease claims, no dosing. Never imply Ministry of Health approval. Approved facts only: 3,200+ לקוחות קיבלו ליווי; לכל אצווה יש תעודת מעבדה; יועצים עם 90+ שעות הכשרה; 45 ימי ליווי ללקוחות חדשים; משלוח 3–7 ימי עסקים; פחות מ־0.2% THC. No invented statistics, reviews, testimonials or people. No cannabis leaves or flowers. Add "המידע אינו ייעוץ רפואי." to any caption that touches health. Add the small on-screen label "נוצר בעזרת AI" (`label`) when the video uses AI footage, an AI voice or the avatar.

## Saving
1. Copy `<id>.mp4` and `<id>-cover.jpg` to `video/<D>/<id>-v<version>.mp4|jpg` in this repo, commit, push (`git -c push.negotiate=true push`), wait until both raw URLs answer 200.
2. Write the post to Rafena Control (`posts/<id>`), status "pending", `isVideo: true`, `videoUrl`, `imageUrl` (the cover), `design: {template: "video", headline: <hook text>, ...}`, and `video: {hook, visual, length, voice, emotion, format, script: [beats], music, aiClips, credits, score: {story, look}}`.
3. Append one line to `video_learning.json` → `log` only when you learned something from metrics (what worked / what didn't).

## Fixes from Matan
Posts with `isVideo: true` and status `fix_requested`: apply the newest entry in `fixes` exactly (`types` = which part: hook, cut and pace, captions, voice, avatar, music, length, end and CTA, a problematic claim; `where` = time range; `text` = what he wants). Re-render only what's needed, keep the old version in `versions`, increase `version`, mark the fix done with a one-line Hebrew result, set status "fixed".

## Learn from the numbers
Before planning, read the last 14 days of published videos with `metrics` (views, likes, comments, shares, saves). Rank them; repeat the formats, hooks, voice modes and emotions that won; drop the losers. Write one line on this in `video.learning`.
