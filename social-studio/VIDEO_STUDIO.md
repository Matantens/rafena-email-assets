# Rafena Video Studio — trend remakes (daily)

**One video team, one playbook.** This file is the only video playbook; the daily task "Rafena trend video studio (08:13 Israel)" follows it. The editor tool is `video-studio/vstudio.py` (see step 5). `video-studio/STORYTELLING_PRINCIPLES.md` is a copy of the Editor Brain principles for runs that can't reach Matan's computer.

Goal: find videos that are trending right now, keep their **hook and flow**, and remake them with Rafena's content and products. Every video passes a team vote (≥ 70% yes) before it reaches Matan's panel. Read ART_DIRECTION.md (look, Israeli context, product truth) and the Editor Brain files first:
`C:\Users\Admin\Documents\Rafena\04 Marketing & Campaigns\Video\Editor Brain\` — `taste-book-setup.json`, `STORYTELLING_PRINCIPLES.md`, `WORKFLOW.md` (and `TASTEBOOK.md` once it exists).

## QUALITY BAR — Matan's verdict of 8 Dec 2026 (overrides anything below that conflicts)
Matan rejected the videos made 5–8 Dec: silent, "look like the 90s", and the copy "cannot get any worse". Those videos were a packshot on a flat colour sunburst with fact labels and no sound. That format is banned. Rules:

**A. No sound = no video.** Every video has music at minimum, and a voice when the trend has one. If no audio can be produced or downloaded in this run, make NO video, write nothing to the panel, and say why in the summary. Never submit a silent video with "add the sound in the app".

**B. Real footage, not slides.** At least 70% of the running time is moving footage: people, hands, places, the product being used — AI video clips, licensed free stock footage (Pexels / Pixabay, downloaded through Matan's Chrome, licence checked, no recognisable brands), or footage Matan supplies. A still product image may appear for one beat (the product reveal / end card) and no more. Banned: flat colour or sunburst backgrounds as the main picture, drawn icons, chat-bubble graphics, sticker badges, confetti, a text label on every shot. If the footage can't be had in this run, make NO video.

**C. Top 5 only, and close to the original.** The Trend Scout works in Matan's Chrome on the platforms themselves (TikTok, Instagram Reels) — web articles about trends are not research. Rank candidates by views in the last 14 days and keep only the top 5. The remake follows the chosen video shot for shot: same hook mechanic, same number of beats, same pacing, same kind of shots, same text style and placement, same audio mood. Change only what must change to make it Rafena (subject, words, product) — "change them a bit", not a new idea loosely inspired by it. Save for each video: the original's URL, views, and a beat-by-beat side-by-side (original | ours). If Chrome can't be reached, make NO video.

**D. Copy.** The words follow the original's lines one for one: same number of lines, same length, same rhythm, same joke or tension. One idea per video. Spoken everyday Hebrew, the way a person talks to a friend. Banned: lists of company facts (90+ hours, 3,200+ customers, lab certificate, 45 days) stacked as the body of a video — at most ONE proof point, only where the original has a payoff line; brochure words; explaining the joke. The on-screen text carries the hook in 3–6 words. The CTA is one short line, or none when the original has none.

**E. The team vote must be able to say no.** The 5–8 Dec videos all passed 5 of 5; the vote failed. Every voter now answers three questions before voting, and any "no" is a vote of no: (1) Put next to the original, is ours as good to watch? (2) Would I stop scrolling for this with the sound on? (3) Does it look like 2026 social video, not a slideshow? The separate reviewer gets the original's link and frames alongside ours.

**F. Fewer, better.** One excellent video a day beats two weak ones. Zero is acceptable; a weak one is not.

**G. Research first — no production before the right video is chosen (Matan, 8 Dec 2026).** Nothing is scripted, generated or edited until the research brief exists: the top 5 with URL, views, date and beat map; which ONE was chosen and why it is the right video for Rafena today; and the side-by-side plan (original | ours). Save it with db_write op "set" to "videoResearch/<date>" before any production step, and put the chosen original's link and views in the post. No brief = no video.

**H. Video Editor — new position, and the production route (Matan, 8 Dec 2026).** Higgsfield was renewed on 8 Dec 2026 (Plus plan); production runs there, through the direct connection.
- Order of work: Research (gate G) → Copywriter + Director (script and shot plan matched to the original) → Producer (generates the shots on Higgsfield: choose the model per shot from `models_explore`; product shots start from the real packshot as start image / image reference; quote the cost before each generation and keep one video under 250 credits unless Matan says otherwise) → **Video Editor** → team review → Matan.
- The Video Editor owns the finished video and may send any shot back to the Producer. Editor's pass, in this order: (1) cut and pacing against the original's beat map, no dead frames, hook lands inside the first 2 seconds; (2) every frame that shows the product: label, logo and proportions match the real packshot — a warped or invented label rejects the shot; the product close-up is always the real photo; (3) colour and light consistent across shots and on-brand (ART_DIRECTION); (4) sound: music always, voice where the original has one (the approved Hebrew voice, laid over the picture), levels balanced, no silence; (5) Hebrew captions and the logo are added in our own editor (`vstudio.py`: libass + fribidi), never generated inside the footage — reject footage with garbled Hebrew or any generated text; (6) export 1080×1920, 15–25 s, then watch the contact sheet and listen to the audio track before passing it on.
- The Editor scores the result 1–10 on: hook, footage quality, product truth, sound, captions, overall "would I stop scrolling". Anything under 9 on any line goes back for another pass (max 2 passes); still under 9 → no video today, and the summary says which line failed.
- Other people's videos are studied for structure only. Do not upload a third party's video file to any generator (including Ad Multiplier Recreate) unless Matan has approved that for the specific video; work from the written beat map and our own reference images.

## The team (each is a separate pass with its own checklist)
| Role | Owns |
|---|---|
| Trend Scout (Social Media Director) | finds the trending videos and maps their structure |
| Creative Director | picks which trends to remake and the Rafena angle; final creative vote |
| Copywriter | Hebrew script that keeps the original hook + beat flow; captions; caption text for the post |
| Director | shot list, camera, timing per beat, casting/wardrobe/set per ART_DIRECTION, product shots |
| Video Editor | produces the video with `vstudio.py`: shots, voice, captions, music, following the Editor Brain taste rules |
| Video Editor (final cut — see rule H) | owns the finished video: cut, product truth, colour, sound, captions; can send shots back |
| Brand, Compliance & Hebrew reviewer | product truth, claims, platform rules, Hebrew spelling and pronunciation |

## 0. Fix requests (one procedure — used by the hourly video-fix task and, as a safety net, at the start of the daily run)
Videos with status `fix_requested` in Rafena Control (`posts` where isVideo == true, any date). `fixes` holds the requests; the newest entry is the one to do. `types` names the part (הוק / פתיחה, חיתוך וקצב, כתוביות, קול / הקראה, אווטאר, מוזיקה, אורך, סוף וקריאה לפעולה, טענה בעייתית), `where` the time range, `note` what Matan wants.
1. Set status `fixing` and that entry's status `fixing` (db_write update with ifVersion) so the panel shows it is being worked on. Skip a post another run already set to `fixing` less than 45 minutes ago.
2. Get the recipe: `video.recipe` is a folder in this repo (`video/<date>/<slug>/` with `spec.json` and its assets). Copy it to `video/<date>/<slug>-v<version+1>/` — never overwrite the old one. If the post has no recipe (older pilot videos), rebuild the spec from the post's `video` data, caption and cover with the real product stills, and say so in the result line.
3. Apply exactly what Matan asked for and nothing else. Keep every rule of this playbook (15–25 s, logo on top, safe zone, wording, pronunciation copy for any new spoken line). If his request itself breaks a rule (for example a TikTok line that mentions CBD), do not apply that part; say why in the result line.
4. Re-render with `vstudio.py`. Two reviewers check the export — Brand/Compliance & Hebrew, and the Director — and both must say yes. No full five-vote round for a fix Matan asked for.
5. Publish as in step 7 with `-v<version+1>` file names, then update the post: append the old {v, title, caption, hashtags, videoUrl, videoCdnUrl, imageUrl, videoAsset, coverAsset, video} to `versions`, write the new values, `version`+1, the fix entry {"status":"done","result":"<one short Hebrew line of what changed>"}, status `fixed` (it returns to Matan's queue).
6. If the fix cannot be finished, set the entry {"status":"requested","result":"<why, in Hebrew>"} and status `fix_requested` so the next run retries, and name it in the summary.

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
- **Assemble with `video-studio/vstudio.py` — the only editor.** Write the shot list as `spec.json` in a recipe folder inside this repo: `video/<date>/<slug>/` (spec, stills, voice and music files, all paths relative). Render with `python3 video-studio/vstudio.py video/<date>/<slug>/spec.json OUT`. The recipe folder is committed with the video, so any later run can rebuild or fix it without Matan's computer. When his computer is reachable, also copy the folder to the Editor Brain as `edits/<date>-<slug>/` and the MP4 to `exports/` (never overwrite an existing folder or export; never touch `raw/` or `references/`). Check the report and the contact sheet: duration 15–25 s (outside that = fail, re-cut), sync, no black frames, captions readable, logo top, ending CTA.

### 5b. Editor details, budget, voice
- **What `vstudio.py` does** (spec format in the file header): stills animated with smooth push/pan, video clips trimmed, Hebrew text styles `hook`/`line`/`big`/`cta`/`cap` (libass + fribidi, Rafena fonts), logo top-left, voice + music mixed to -14 LUFS, and it writes `<id>.mp4`, `<id>-cover.jpg`, `<id>-sheet.jpg` (one frame per second) and `<id>-report.json`. Product stills for the video: `studio.py` with `"platform":"story","logo":false` and the real packshots.
- **Budget (Higgsfield credits):** check `balance` first. Daily cap 80 credits across both videos (one `seedance_2_5` 720p clip ≈ 35; `minimax_hailuo` 6 s 1080 ≈ 10 is the cheaper motion option; music ≈ 4.5 per 30 s; voice a few credits). Below 150 credits: no AI clips or voice, stills + captions only, and say so in the summary. The step-5 "max 2 clips per video / 8 a day" is an upper limit, never a target.
- **Voice (approved by Matan 4 Dec 2026: "Talia"):** use the AI voice only while `video-studio/video_learning.json` → `voice.approved` is true (Matan approves a voice after hearing it). Until then: captions-only videos with music. When approved, mix voice modes across the week (captions-only, AI voice, and Matan's avatar once `avatar` exists there); never invent a presenter or show anyone as a real customer or named adviser.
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
1. Commit the MP4, the cover JPEG and the recipe folder: `social/<date>/video-<slug>-v<version>.mp4|.jpg` and `video/<date>/<slug>/`. Push (`git pull --rebase` first if rejected) and note the commit hash H (`git rev-parse HEAD`).
2. Two URLs per video:
   - `videoUrl` = `https://raw.githubusercontent.com/Matantens/rafena-email-assets/main/social/<date>/<file>.mp4` — wait until it answers 200. Used for checks only (GitHub serves it as a generic file, which social networks may refuse).
   - `videoCdnUrl` = `https://cdn.jsdelivr.net/gh/Matantens/rafena-email-assets@<H>/social/<date>/<file>.mp4` — pinned to the commit hash, served as real `video/mp4`. **This is the URL the publisher sends to Instagram, TikTok and Facebook.** (The workspace cannot open jsdelivr; do not test it with curl.) Keep each MP4 under 20 MB.
3. Upload the same MP4 and cover to the app with the claude-artifacts `upload_asset` tool (slug 4fdc8654-4bc6-407d-9334-5d68cd0347c0, names `<post id>-v<version>.mp4|.jpg`) and keep the returned ids as `videoAsset` and `coverAsset` — the app can only play its own assets.
4. db_write `posts/<date>-vid-<n>` (never overwrite an existing document):
`{date, order: 10+n, net, kind:"ריל", isVideo:true, videoUrl, videoCdnUrl, videoAsset, coverAsset, imageUrl (cover, raw URL), title, caption, hashtags, link, slot, goal, why, design:{template:"video", headline:<hook text>}, video:{hook, visual, length:"<n> שניות", trend, trendUrl, sound, voice:"captions"|"ai-voice"|"avatar", aiClips:<n>, recipe:"video/<date>/<slug>/", script, pronunciation}, review:{votes:[{role, vote:"yes"|"no", note}], pct, rounds}, studio:{concept, credits}, status:"pending", version:1, versions:[], fixes:[], checks:{claims, policy, brand, link}, createdAt}`.
Matan approves, asks for a fix, or rejects there. One post = one network (`net`): make a separate post document per network when the same video goes to several.
