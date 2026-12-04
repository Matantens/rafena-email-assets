# Rafena Video Studio — trend remakes (daily)

Goal: find videos that are trending right now, keep their **hook and flow**, and remake them with Rafena's content and products. Every video passes a team vote (≥ 70% yes) before it reaches Matan's panel. Read ART_DIRECTION.md (look, Israeli context, product truth) and the Editor Brain files first:
`C:\Users\Admin\Documents\Rafena\04 Marketing & Campaigns\Video\Editor Brain\` — `taste-book-setup.json`, `STORYTELLING_PRINCIPLES.md`, `WORKFLOW.md` (and `TASTEBOOK.md` once it exists).

## The team (each is a separate pass with its own checklist)
| Role | Owns |
|---|---|
| Trend Scout (Social Media Director) | finds the trending videos and maps their structure |
| Creative Director | picks which trends to remake and the Rafena angle; final creative vote |
| Copywriter | Hebrew script that keeps the original hook + beat flow; captions; caption text for the post |
| Director | shot list, camera, timing per beat, casting/wardrobe/set per ART_DIRECTION, product shots |
| Video Editor (Editor Brain) | produces the video: shots, voice, captions, music/sfx, FFmpeg assembly per WORKFLOW.md |
| Brand, Compliance & Hebrew reviewer | product truth, claims, platform rules, Hebrew spelling and pronunciation |

## 1. Trend scout (Matan's Chrome, read only)
Look at what is trending this week for Israeli and global audiences: TikTok (Discover, Creative Center trending videos/hashtags/sounds — IL), Instagram Reels (Explore, Reels tab, trending audio), YouTube Shorts (trending), Facebook Reels. Pick 6–10 candidates with high views/shares relative to account size, posted in the last 14 days, whose format can carry a wellness/CBD/brand-trust message.
For each, write a **beat map**: URL, platform, views (as shown), audio (trend name), the hook (exact first 1–3 s: words, on-screen text, visual), then every beat with start–end seconds (setup, turn, reveal, payoff, CTA), shot types, text style, length, why it works (per STORYTELLING_PRINCIPLES).
Rules: never download, re-upload or reuse anyone's footage, voice, music or face; never copy their exact words — keep the *structure*, write our own. Never like/follow/comment.

## 2. Creative Director selects
Choose today's videos (default **2 a day** until the budget allows more), each from a different trend and platform. For each: the Rafena angle (product / lifestyle / adviser service / transparency / Israeli moment), the target platform, the goal and CTA.
Platform rules: TikTok & YouTube → brand trust only, **no product, no CBD/oil/המפ words**. Instagram & Facebook → product allowed (real Nature-Pharm only).

## 3. Copywriter — script
- Same hook mechanics and beat timings as the trend (±20%), our own words, natural spoken Hebrew, gender-neutral plural, 15–30 s.
- Deliver: beat table (sec, voice line, on-screen text, visual), on-screen captions, post caption + hashtags.
- **Pronunciation script:** a second copy of every spoken line with full niqqud on any word that could be misread, and phonetic respelling for brand/foreign words (ראפנא = "ra-FE-na", CBD = "סי-בי-די", Nature-Pharm = "נייצ׳ר פארם"). This copy is what the voice engine reads.
- Content rules: המפ not קנאביס; no medical or therapeutic promises; approved facts only; never imply MoH approval; "המידע אינו ייעוץ רפואי" in the post caption when health is touched.

## 4. Director — direction
Per beat: shot description, framing, camera move, duration, light and colour (ART_DIRECTION), wardrobe/props, transition, text placement (safe zones 9:16: keep text out of top 170 px, right 150 px, bottom 430 px), sound cue. Product shots: the real packshot (`products/`), composited or used as the start frame — never an invented label.

## 5. Video Editor — production
- **Shots (in order of preference, cheapest first):**
  a. Studio images (`studio.py` + ChatGPT scenes) animated in FFmpeg (push-in, pan, parallax cut-outs, speed ramps).
  b. Short AI clips only where motion is essential: Higgsfield `seedance_2_5`, 9:16, 720p, 4–6 s, `generate_audio:false`, start_image = a studio image (≈35 credits per 5 s). **Max 2 AI clips per video, max 8 per day.** Check every clip for warped hands/faces/labels; reject bad ones.
- **Voice:** Higgsfield `elevenlabs_v4` (Hebrew), reading the pronunciation script; calm, warm, natural pace. If a word is mispronounced, fix the niqqud/respelling and regenerate that line only.
- **Captions:** `.ass` file rendered with the FFmpeg `subtitles` filter (libass + fribidi, RTL correct) — never `drawtext` for Hebrew. Fredoka/Rubik, Rafena colours, word-by-word or line timing matching the trend's style.
- **Music:** no copyrighted trend audio inside the file. Use original music (ElevenLabs Music, instrumental) in the trend's mood; note the trend sound's name in the post so Matan can add it in the app when posting.
- Assemble per Editor Brain WORKFLOW (recipe folder `edits/<date>-<slug>/`, build.sh with full ffmpeg path and -nostdin, export to `exports/<date>-<slug>.mp4`, 1080×1920, H.264 -preset veryfast, AAC, ≤ 60 MB). Check: duration, sync, no black frames, captions readable, logo top, ending CTA.

## 6. Team vote (≥ 70% to pass)
Five voters: Creative Director, Director, Copywriter, Social Media Director, Brand/Compliance & Hebrew. Each watches the export (frames + audio check) and votes yes/no with one line. Hebrew reviewer must confirm every spoken word against the script; if transcription is available, transcribe the export and diff it with the script (any wrong word = no).
- ≥ 4 of 5 yes (80%) → passes (70% rule; with 5 voters that means 4).
- Otherwise: fix what the "no" votes name, re-export, vote again (max 2 rounds). Still failing → drop it and log why.
- Any compliance "no" (claim, product truth, TikTok CBD mention) blocks regardless of the count.

## 7. To Matan's panel
Upload the MP4 and a cover JPEG to the repo `social/<date>/video-<slug>.mp4|.jpg`, push, wait for 200, then db_write `posts/<date>-vid-<n>`:
`{date, order: 10+n, net, kind:"ריל", isVideo:true, videoUrl, imageUrl (cover), title, caption, hashtags, link, slot, goal, why, video:{hook, visual, length, trend, trendUrl, sound}, review:{votes:[{role, vote:"yes"|"no", note}], pct, rounds}, studio:{concept, credits}, status:"pending", version:1, versions:[], fixes:[], checks:{claims, policy, brand, link}, createdAt}`.
Matan approves, asks for a fix, or rejects there.
