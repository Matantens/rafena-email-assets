# Rafena Video Studio — trend remakes (daily)

**One video team, one playbook.** This file is the only video playbook; the daily task "Rafena trend video studio (08:13 Israel)" follows it. The editor tool is `video-studio/vstudio.py` (see step 5). `video-studio/STORYTELLING_PRINCIPLES.md` is a copy of the Editor Brain principles for runs that can't reach Matan's computer.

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

## 0. Fixes first (before any new video)
Videos with status `fix_requested` in Rafena Control (`posts` where isVideo == true, any date): apply the newest entry in `fixes` exactly. `types` names the part (הוק / פתיחה, חיתוך וקצב, כתוביות, קול / הקראה, אווטאר, מוזיקה, אורך, סוף וקריאה לפעולה, טענה בעייתית), `where` the time range, `text` what Matan wants. Re-render only what's needed from the same recipe/spec, keep the old version by appending {v, title, caption, hashtags, videoUrl, imageUrl, video} to `versions`, increase `version`, upload as `-v<version>`, mark that fix {"status":"done","result":"<one short Hebrew line>"} and set status `fixed`. A fixed video goes through the team vote again.

## 1. Trend scout (Matan's Chrome, read only)
Look at what is trending this week for Israeli and global audiences: TikTok (Discover, Creative Center trending videos/hashtags/sounds — IL), Instagram Reels (Explore, Reels tab, trending audio), YouTube Shorts (trending), Facebook Reels. Pick 6–10 candidates with high views/shares relative to account size, posted in the last 14 days, whose format can carry a wellness/CBD/brand-trust message.
For each, write a **beat map**: URL, platform, views (as shown), audio (trend name), the hook (exact first 1–3 s: words, on-screen text, visual), then every beat with start–end seconds (setup, turn, reveal, payoff, CTA), shot types, text style, length, why it works (per STORYTELLING_PRINCIPLES).
Rules: never download, re-upload or reuse anyone's footage, voice, music or face; never copy their exact words — keep the *structure*, write our own. Never like/follow/comment.

## 2. Creative Director selects
Choose today's videos (default **2 a day** until the budget allows more), each from a different trend and platform. For each: the Rafena angle (product / lifestyle / adviser service / transparency / Israeli moment), the target platform, the goal and CTA.
Platform rules: TikTok & YouTube → brand trust only, **no product, no CBD/oil/המפ words**. Instagram & Facebook → product allowed (real Nature-Pharm only).

## 3. Copywriter — script
- **Length: every Rafena video is 15–25 seconds (hard rule, set by Matan).** Keep the trend's hook mechanics and beat order; if the trend is longer, compress its beats proportionally to fit 15–25 s (the hook stays in the first 1–3 s). Our own words, natural spoken Hebrew, gender-neutral plural.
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
- Assemble per Editor Brain WORKFLOW (recipe folder `edits/<date>-<slug>/`, build.sh with full ffmpeg path and -nostdin, export to `exports/<date>-<slug>.mp4`, 1080×1920, H.264 -preset veryfast, AAC, ≤ 60 MB). Check: duration is 15–25 s (outside that = fail, re-cut), sync, no black frames, captions readable, logo top, ending CTA.

### 5b. Editor tool, budget, voice gate (added 4 Dec 2026)
- **Render with `video-studio/vstudio.py`** (`python3 video-studio/vstudio.py spec.json OUT`; spec format in the file header): stills animated with smooth push/pan, video clips trimmed, Hebrew text styles `hook`/`line`/`big`/`cta`/`cap` (libass + fribidi, Rafena fonts), logo top-left, voice + music mixed to -14 LUFS, and it writes `<id>.mp4`, `<id>-cover.jpg`, `<id>-sheet.jpg` (one frame per second) and `<id>-report.json`. Put the spec and the command in the recipe folder's `build.sh`, so the rerun rule of the Editor Brain still holds. Product stills for the video: `studio.py` with `"platform":"story","logo":false` and the real packshots.
- **Budget (Higgsfield credits):** check `balance` first. Daily cap 80 credits across both videos (one `seedance_2_5` 720p clip ≈ 35; `minimax_hailuo` 6 s 1080 ≈ 10 is the cheaper motion option; music ≈ 4.5 per 30 s; voice a few credits). Below 150 credits: no AI clips or voice, stills + captions only, and say so in the summary. The step-5 "max 2 clips per video / 8 a day" is an upper limit, never a target.
- **Voice gate:** use the AI voice only while `video-studio/video_learning.json` → `voice.approved` is true (Matan approves a voice after hearing it). Until then: captions-only videos with music. When approved, mix voice modes across the week (captions-only, AI voice, and Matan's avatar once `avatar` exists there); never invent a presenter or show anyone as a real customer or named adviser.
- **AI disclosure:** add the small on-screen label "נוצר בעזרת AI" (`label` in the spec) when a video uses AI footage, an AI voice or the avatar.
- **Higgsfield downloads (via Matan's Chrome):** results live on `d8j0ntlcm91z4.cloudfront.net`, which the workspace and the computer's shell cannot reach. Download them through Matan's own Chrome instead: open the file URL in your own new tab; for audio/video use the player's ⋮ menu → Download, or run `fetch(location.href)` → blob → an `a download` link named `rafena-<date>-<slug>-<part>.<ext>`. Chrome saves to `C:\Users\Admin\Desktop\Social Images\New image created`; wait until the file appears (no `.crdownload`), then stage it from there (or use it in place with device_bash). If it does not appear within 60 s, check Chrome's download location (chrome://settings/downloads must be that folder, "Ask where to save" off) and say so in the summary; only then fall back to stills + captions.
- **Spoken wording (Matan, 4 Dec 2026):** in voice-overs say **"שמן סיבידי"**, never "שמן המפ" (in the pronunciation copy write it as "שֶׁמֶן סִי-בִּי-דִי"). The word קנאביס is never used. TikTok videos still never mention CBD/סיבידי/oil at all.
- **Limits:** 1080×1920, **15–25 s**, file under 50 MB; text inside the safe zone (y 230–1440).

## 6. Team vote (≥ 70% to pass)
Five voters: Creative Director, Director, Copywriter, Social Media Director, Brand/Compliance & Hebrew. Each watches the export (frames + audio check) and votes yes/no with one line. Hebrew reviewer must confirm every spoken word against the script; if transcription is available, transcribe the export and diff it with the script (any wrong word = no).
- ≥ 4 of 5 yes (80%) → passes (70% rule; with 5 voters that means 4).
- Otherwise: fix what the "no" votes name, re-export, vote again (max 2 rounds). Still failing → drop it and log why.
- Any compliance "no" (claim, product truth, TikTok CBD mention) blocks regardless of the count.

## 7. To Matan's panel
Upload the MP4 and a cover JPEG to the repo `social/<date>/video-<slug>.mp4|.jpg`, push, wait for 200, then db_write `posts/<date>-vid-<n>`:
`{date, order: 10+n, net, kind:"ריל", isVideo:true, videoUrl, imageUrl (cover), title, caption, hashtags, link, slot, goal, why, video:{hook, visual, length, trend, trendUrl, sound, recipe:"edits/<date>-<slug>/" (Editor Brain folder, so a fix can rebuild it), script, pronunciation}, review:{votes:[{role, vote:"yes"|"no", note}], pct, rounds}, studio:{concept, credits}, status:"pending", version:1, versions:[], fixes:[], checks:{claims, policy, brand, link}, createdAt}`.
Then upload the same MP4 and cover to the app with the claude-artifacts `upload_asset` tool (slug 4fdc8654-4bc6-407d-9334-5d68cd0347c0, names `<post id>-v<version>.mp4|.jpg`) and store the returned opaque ids on the post as `videoAsset` and `coverAsset` — the app can only play its own assets (remote video URLs are blocked inside the app); `videoUrl` (raw GitHub) stays for the publisher. Rafena Control plays `videoAsset` (else `videoUrl`) in the preview (cover = `imageUrl`). Use the template `design: {template:"video", headline:<hook text>}` and `video.voice` ("captions" | "ai-voice" | "avatar"). Matan approves, asks for a fix, or rejects there.


## 8. Fix requests (handled by the video-fix task, as fast as possible)
When Matan asks for a fix in Rafena Control the post gets status "fix_requested" and a new entry in "fixes" ({types, note, status:"requested"}). The video-fix task picks it up within minutes:
1. Set status "fixing" and the entry's status "fixing" (so the panel shows it is being worked on).
2. Open the post's recipe folder (video.recipe). Copy it to a NEW folder `<recipe>-v<n+1>/` — never overwrite the old one.
3. Apply exactly what Matan asked for, nothing else (text, caption, voice line, cut, music, shot, length). Keep 15–25 s, logo on top, safe zones, Hebrew pronunciation copy for any new spoken line.
4. Rebuild and export `exports/<date>-<slug>-v<n+1>.mp4`; quick check by the Hebrew/compliance reviewer and the Director (both must say yes; no full 5-vote round needed for a fix Matan asked for).
5. Push the new MP4 + cover as `social/<date>/video-<slug>-v<n+1>.mp4/.jpg`, wait for 200, then update the post: push the old {v, caption, hashtags, videoUrl, imageUrl} to "versions", new videoUrl/imageUrl/caption, version+1, fix entry {status:"done", result:"<one short Hebrew line of what changed>"}, status "fixed" (it returns to Matan's queue).
6. If the fix cannot be done (missing recipe, tool failure), set the entry {status:"requested", result:"<why, in Hebrew>"} and status "fix_requested" so it is retried, and say why in the summary.
