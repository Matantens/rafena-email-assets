# Rafena Video Studio — playbook v4 (14 Dec 2026)

**One team, one playbook.** This replaces v3 (archived in `archive/VIDEO_STUDIO_v3_2026-12-13.md`). Sources: Matan's directives in `owner/OWNER_DIRECTIVES_2026-12-14.md` and the reference study in `references/REFERENCE_LIBRARY.md`. Read both, plus `ART_DIRECTION.md` (look, Israeli context, product truth) and `video-studio/STORYTELLING_PRINCIPLES.md`, before any creative work.

> We are not getting better at generating AI videos. We are getting better at making exceptional ads, and using AI to produce them as efficiently as possible.

## §0 PRODUCTION FLOW v5 — Matan, 21 Dec 2026 (overrides anything below that differs)
After approving the Bamba UGC (21 Dec) Matan set the standard for every video from now on: "create video like that".
**Limits:** 20-30 s maximum (the story decides inside that range), Rafena fonts (Fredoka subtitles, `captionStyle: "capb"`, ראפנא highlighted), **under 150 Higgsfield credits per video, all attempts included.** At ~7 credits per second of Seedance 2.5 720p, plan at most ~18-20 s of generated footage with room for one retry; anything longer is cut by design, not by re-rendering.
**The 8 steps:**
1. **Idea** for a review video (product review or service review; product and character rotate).
2. **Script** written (six-beat UGC structure: hook, condition, what I tried, solution, after 4 weeks, product + company) and **approved by Matan** before any image or render.
3. **Main image in ChatGPT (free)**, Matan's Chrome, new chat per image.
4. **Humanise it:** describe the image as a detailed JSON prompt (older-phone realism + avoid-list, `video-studio/knowledge/references/ugc_workflow_maxximalist.md`), then generate it again in ChatGPT from that JSON.
5. **Higgsfield** gets the images: **two per shot (first frame and last frame)** of the locked characters, and makes the video with native audio (Seedance 2.5 omni_reference, start_image + end_image, character refs, real packshot ref where the bottle appears). No Higgsfield image generation unless ChatGPT can't be reached.
6. **Subtitles** in vstudio.py: Fredoka, big, centred, ראפנא in coral, placed per shot off faces/dog/bottle; no burned-in AI tag.
7. **Internal approval:** Art Director, Copywriter and the Creative team review (independent agents: look, Hebrew copy, script vs transcript, product truth, character continuity, the six beats). Fix before step 8.
8. **To Rafena Control** for Matan's approval (§10: posts `pending`, FB Reel + Instagram; AI flag set in the platform).
**Update 22 Dec 2026 (Matan):** everything is automated: step 2 no longer waits for Matan (the fresh Challenger, min 85, is the gate) and the run continues through step 8 in one pass; Gates A and B below are retired. No lab certificates on any video. For now every video uses English-speaking characters with Hebrew subtitles.
**Update 23 Dec 2026 (Matan, live):** speech is now **Hebrew** with good pronunciation (phonetic/niqqud spelling of names in the prompt, whisper check word by word); characters must have natural eyes looking straight into the lens; scripts must be genuinely funny, native Israeli Hebrew, built to get a reaction — the copywriter works to the brief in `owner/OWNER_DIRECTIVES_2026-12-14.md` (23 Dec).
**Update 27 Dec 2026 (Matan): language settled: English speech with Hebrew subtitles** for every video (the 23 Dec Hebrew-speech note was for RV05 only). Eyes-to-lens and funny-script rules from 23 Dec still apply.
**Lessons from UGC 01 that apply:** never let the model perform an action the line only mentions (e.g. dripping): state "the bottle stays closed"; give every shot a start frame of the locked character in that setting (prevents hair/coat drift); keep the light the same across shots.

## The five pillars (all must hold)
1. **Creativity:** an idea nobody expects.
2. **Relatability:** a human experience everybody recognises.
3. **Cinematic realism:** an extraordinary story that feels believable.
4. **Unpredictability:** an ending the audience can't anticipate.
5. **Production intelligence:** maximum impact, minimum unnecessary rendering.

**Gate rule above all:** the product must be the joke or the solution. If the Rafena logo could be swapped for another brand, the idea is rejected.

## Cadence
- **Daily run (08:13):**
  - fix requests (§9)
  - research and learning (trends, Israeli moments, real metrics of published posts)
  - move the active ad one stage forward when its gate is open
  - never render without an open Gate B
- **Concepts:** 2–3 new concept batches a week go to Matan.
- **Production:** about one strong ad a week. Zero is better than a weak one.

## The flow — 8 stages, 2 owner gates
Each stage writes its output into the ad's folder `video/<id>/` (`brief.md`, `concepts.md`, `script.md`, `treatment.md`, `animatic/`, `plan.json`, `render_log.json`, `spec.json`, `qc.md`, `learning.md`) and updates `videoPipeline/<id>` in the database (stage, status, links).

### Stage 1 — Brief (Strategist + Learning)
1. Read `video-studio/knowledge/` first: lessons, failures and fixes, the character bible, past ads, and Matan's feedback.
2. Name **one human insight** the Israeli audience recognises (the constitution's territory, "everyday problems feel huge", is one option, not a formula).
3. Write down: audience, situation, emotion, cultural moment, the Rafena truth it connects to, the goal, and the platform.

### Stage 2 — Concepts and challenge (Creative Director, Comedy Writer, Challenger)
- Write **at least 5 genuinely different concepts**, using different mechanisms (A–G in the constitution, plus new ones).
- Each concept gets the 17 fields from the constitution.
- ChatGPT (Matan's Chrome) is one voice in the room, used for options and Hebrew lines. It is not the sole author.
- The **Challenger** runs as a fresh agent with no access to the brainstorm. It attacks each concept: is it original, would anyone watch it voluntarily, is it predictable, is the brand forced, is the joke strong enough, and would a top agency make it?
- Score with the concept scorecard (minimum 85; originality, hook, payoff and brand each at least 8/10). The numbers guide the choice; the written reasons decide.
- Check every concept against the reference standard and against what we've already made, so we don't repeat a hook, genre, narrator or structure.

### Stage 3 — Script (Writer + Director)
- Write the full timed script for the best concept, with Hebrew that sounds natural and Israeli.
- Read it aloud and time it. Cut every unnecessary word.
- Prefer narration, reactions, sound and silence over on-camera dialogue until a Hebrew lip-sync test has passed.

#### ▶ GATE A — Matan approves the concept and script
Send Matan the top 3 concepts (one-line premise, insight, why it surprises, Rafena connection, risks), the recommended one with its script, and any claim questions. **No storyboard or rendering before his yes.**

### Stage 4 — Pre-production (Director, DP, Production Engineer)
- **Treatment:** what the audience knows and believes, and when that changes; camera language; light and palette; sound approach.
- **Shot list:** for each shot, its purpose, the characters, the action, the camera, the duration, the sound, continuity needs, risks and acceptance criteria. Every shot must justify itself.
- **Feasibility pass by the engineer:** risky interactions, faces, lip-sync, product accuracy, continuity. Replace hard events with an ellipsis, a reaction, a close-up, sound or compositing where that is as strong.
- **Characters** (§3) and **locations:** create or reuse locked references.
- **Plan and budget:** for each shot, the model, method, references, expected attempts and credits. Record the predictions (quality, retention, attempts, cost, time).

### Stage 5 — Animatic (Editor + Sound)
- Build the full timed ad from stills (ChatGPT or Higgsfield images, about 1–2 credits each), with a temporary voice (Talia or another tested voice), sound effects, music and on-screen text, cut in `vstudio.py`.
- If it doesn't work as an animatic, fix the idea. Don't expect motion to save it.
- Run an independent review of the animatic before Gate B.

#### ▶ GATE B — Matan approves the animatic and budget
Send the animatic MP4, the shot plan, the credit budget for this ad (default ceiling 250 including the animatic unless Matan sets another), and the risks. **No motion render before his yes.**

### Stage 6 — Production (Engineer + Video artist)
- Render the riskiest shots first. Inspect every result: sheet, label crop, faces, continuity. Each shot is accepted, accepted with a post fix, rejected, or sent to a different method.
- **Retry protocol:**
  - Attempt 1: best validated setup.
  - Attempt 2: change only the variable that caused the defect.
  - Attempt 3: rethink the framing, model, references or method.
  - After that: stop, write down the cause, and escalate. Don't spend more.
- **Lock accepted footage.** Log every attempt in `render_log.json` and in `video-studio/knowledge/render_log.jsonl`: id, shot, attempt, model, prompt version, settings, refs, credits, outcome, failure reason, fix.
- Before each render, check `knowledge/failures.md` for known traps.

### Stage 7 — Post and QC (Editor, Sound, Colour/VFX, QC)
- Cut, sound (voice, foley, music, silence), grade, composite, and add text and logo in `vstudio.py`. Product shots use the real packshot (§4).
- Transcribe the voice-over (faster-whisper, works here since 14 Dec) and diff it against the script. Any wrong word fails.
- **Independent final review:** a fresh agent that hasn't seen the production gets the contact sheet, key frames, the transcript, the script, the rules and the reference library. It scores with the final scorecard (minimum 90; hook and payoff each at least 9; originality, cinematic execution and brand each at least 8), with timestamped evidence, plus pass/fail for compliance, product truth, rights and technical quality. Claims are judged for organic and paid use separately.
- Weigh cost against benefit before any extra render. Separate must-fix items from nice-to-have.

### Stage 8 — To Matan, publishing and learning
- **Matan gives the final approval** in Rafena Control (§10). We never publish to a network ourselves.
- **After publishing:** collect real metrics at 24 h, 72 h, 7 d and 30 d (Buffer `get_aggregated_post_metrics` / post metrics, or the Make metrics scenario). Never invent numbers.
- **Learning report** in `learning.md`: what worked or failed creatively and technically, which renders were unnecessary, which failures were preventable, predictions against actuals, and what changes next time. Add lessons to `knowledge/` as hypothesis, observation or validated rule. Don't change procedure on one result.

> **Rule added 15 Dec 2026 (Matan):** what Matan reviews is always moving footage. A still-image animatic is an internal tool only and is never shown or sent as a version of the ad. Gate B shows real motion test shots (hero shots rendered at full quality, with in-sync sound and the proposed type treatment), plus the budget for the rest.

## §1b AI UGC craft (from Maxximalist's "Ultra-Realistic AI Videos" workflow, 20 Dec 2026)
Full breakdown, prompt template structure and transcript: `video-studio/knowledge/references/ugc_workflow_maxximalist.md`.
- The first frame decides most of the result: make it look like a real phone photo (slightly soft, imperfect light, real skin, ordinary room), not a polished render.
- Sound must match the room: bathroom echo, street wind and cars, kitchen hum. Native model audio or foley recorded to the space, never a clean studio voice over a noisy scene.
- Use a real phone video as a **motion/framing reference only** (Seedance 2.5 video reference on Higgsfield), never its person, face, voice or exact performance.
- Hebrew to-camera speech needs a lip-sync test that passes Matan's native listen before it ships; until then prefer English with Hebrew subtitles, voice-over, or reaction-led UGC.
- A recurring Rafena UGC character (§3, locked references) is better than a new face every time.

## §1c Every third video is an AI UGC (Matan, 20 Dec 2026)
Matan: "This is the best flow to create AI UGC's, I would like you to use the same methods on our videos, each 3 video should be a UGC referring to Rafena products, make a product review, service review."
- **Cadence:** of every three finished videos, one is an AI UGC (videos 3, 6, 9…; count finished videos in `videoPipeline`). Alternate the two types: **product review** (a person reviewing a specific Rafena product, a different product each time) and **service review** (the personal adviser, 45 days of support, guidance, delivery, lab certificate).
- **Method = §1b in full:** a real TikTok UGC clip as the motion/performance reference (new invented person, never the creator's face or voice); first frame built with a JSON-style prompt in Nano Banana Pro or a Seedance 2.5 frame, made to look like an older phone photo; the six-part prompt (format & references, body language, exact dialogue, voice & emotion, product interaction, timing/camera/restrictions); Seedance 2.5 references mode, 9:16, 720p; sound that matches the room. Breakdown: `video-studio/knowledge/references/ugc_workflow_maxximalist.md`.
- **UGC structure (Matan, 21 Dec 2026, after rating UGC 01 take 1 "4 out of 10"). Every UGC follows these six beats in order:**
  1. **Hook** in the first 1-2 s (a line or moment that stops the scroll).
  2. **The condition:** name the problem (e.g. anxiety, pain, joints, old age, restlessness).
  3. **What I've already tried** (and why it didn't work).
  4. **Here is the solution:** the Rafena product enters.
  5. **Proof over time:** "I've tried it, and after 4 weeks everything got better."
  6. **The product and the company** (name, product, Rafena) to close.
  Note the platform risk of condition/effect claims in each post's `why` (Meta paid ads likely to reject; organic is safer).
- **Subtitles (Matan, 21 Dec 2026):** the Rafena font (Fredoka, vstudio `captionStyle: "capb"`, ~92 px at 1080 wide), ivory with an ink outline, centred horizontally, a quick pop-in per line; **ראפנא is always highlighted** in coral (`*ראפנא*` in the caption text), plus one key phrase per beat where it helps (e.g. *ארבעה שבועות*). Short lines (≤ ~16 characters), and move each line up or down per shot so it never covers a face, the dog or the bottle. The subtitles should complement the video, not sit on it as a box.
- **Look:** she holds the phone herself (handheld selfie framing, natural arm-length movement), never a propped phone. Setting: not a kitchen; a living room, bedroom, balcony or outdoors (park, beach, street). The presenter is an attractive, likeable woman; creativity is the playground.
- **Script tone:** an honest, funny confession or a suspicious-then-won-over story, not a sales pitch. The product or the service must be the reason the story exists. Facts in speech only from the approved list; specs (45 days, mg) go in the end caption, not the dialogue.
- **Language (Matan, 20 Dec 2026): UGC may be spoken in English with Hebrew subtitles.** This is the default for UGC: natural American/Israeli-accented English, Seedance native voice, Hebrew subtitles timed per line (designed type, never over the product or the face). No Hebrew lip-sync test needed. In English speech "CBD oil" is fine; subtitles use "שמן סיבידי".
- Gates A and B still apply. The AI label stays.

## §2 Production cost optimisation (Matan, 14 Dec)
Aim for the highest ad quality at the lowest justified cost. Never trade away originality, cinematic quality, acting, comedic timing or brand integrity to save money. The stack, the measured prices and the decision engine are in `TECH_STACK.md`.
- **Classify every shot** at Stage 4:
  - **A, hero:** hook, reveal, payoff, product.
  - **B, story.**
  - **C, support.**
- **Before authorising any render,** check whether existing footage, a still with camera motion, compositing, an edit or ellipsis, a reaction, sound, motion transfer or a reusable asset gives the same result. Record that comparison in `plan.json`.
- **Use premium models only where they make a real difference** (tier A: Seedance 2.5 / Veo 3.1). Use lower-cost models for tiers B and C (Kling, Veo Lite, Wan, MiniMax, Seedance Flash or the 480p draft) whenever they meet the same acceptance criteria. Validate each model on our own shot types before relying on it.
- **Metric:** cost per accepted second, not cost per generation. Log credits, attempts, acceptance and quality per shot in `render_log.jsonl`, and per ad in `video-studio/knowledge/costs.jsonl`.
- **Baseline:** the first 10 ads. **Target to investigate:** a mature variable cost of about $20–30 for a standard 30 s ad, and under $10 for simpler ones (≈ 400–600 and ≈ 200 credits on Higgsfield Plus at ≈ $0.049 per credit). These are optimisation targets, not spending limits. A flagship ad can get more when its potential justifies it, approved at Gate B.

## §3 Character consistency (Matan, 14 Dec: highly important)
- **Character bible** in `video-studio/knowledge/characters/<id>.md`: name, age, look, wardrobe, personality, voice, movement, and the **locked reference images** (front, three-quarter, profile, full body; stored in the repo and imported to Higgsfield, ids recorded).
- Build each character once, as a ChatGPT or Higgsfield character sheet, approve it, then **lock** it with a version number. Every shot uses the same references (`image_references` and the first and last frames made from them). Never redescribe a character from scratch.
- Where Higgsfield supports it, register the character as a reusable element (`elements_create` / Soul character) and reuse its id.
- Check continuity on every accepted shot: face, hair, wardrobe, props, light direction. Any drift means the shot is rejected.
- Build a **recurring Rafena cast** over time (as Liberty has Doug and KFC has the Colonel) while changing the stories, genres and mechanisms. Don't default to one character.

## §4 Product truth (unchanged, mandatory)
- Real Nature-Pharm products only (`social-studio/products/`, `products.json`). Never redraw, relabel or invent packaging.
- AI models still invent small label text, even with packshot references (13 Dec: "30 mL", made-up text under CBD OIL). Wherever a label is readable, **composite the real packshot** frame by frame: keyframed size and position, the scene's grade, rim light, grain, contact shadow and ground over the base. See `video/2026-12-13/wolves-v2/README.md`.
- On-screen text never covers a label.

## §5 Compliance
- Write שמן CBD / CBD. Never שמן המפ, never קנאביס. In the voice-over say "שמן סיבידי"; on screen "CBD" is fine.
- No real people: no face swaps, no cloned voices, no likeness of a real creator or public figure.
- **AI UGC videos are allowed (Matan, 20 Dec 2026).** A realistic AI person may talk to camera about a Rafena product in a UGC style. Guardrails: the AI label stays on the video (Meta/TikTok also require it for realistic AI people); no star ratings, "verified buyer" or review-site framing; no named "real customer" claims; effect claims only within the 14 Dec claims rule (calming, relaxation, everyday stress; never cure/treat/disease); note the paid-ads risk in `why`. Outside video UGC, invented written testimonials and reviews stay banned.
- "המידע אינו ייעוץ רפואי" in the post caption when health is touched.
- **AI label (Matan, 21 Dec 2026): no burned-in "נוצר בעזרת AI" text on the video.** Disclose through the platform instead: set the post's AI-generated flag (`isAiGenerated` / Meta "AI info", TikTok "AI-generated content") when it is published. Note it in the post's `checks`.
- **Claims (Matan, 14 Dec 2026):** effect claims (e.g. calming, relaxation, everyday stress) are **allowed in any video**. Note the platform risk (Meta/TikTok restrictions on CBD health claims, especially in paid ads) in the post's `why`. "Honest limitations" stays a strong creative route, and a true fact (lab certificate per batch, full-spectrum, personal guide, 45 days of support, advisers with 90+ hours of training, 3,200+ customers guided) still makes the best payoff.
- **TikTok and YouTube:** brand-trust content only. No product, no CBD/oil/המפ words.

## §6 Technical routes (validated)
- **Footage:** Higgsfield. Pick the model per shot; the default is `seedance_2_5` at 720p, `omni_reference`, with start and end frames and references. Quote costs with `estimate_video_cost` before generating, and batch with `generate_video_batch`.
- **Getting inputs into Higgsfield:** push images to this repo, then `media_import_url` from a raw GitHub URL (use the commit hash in the URL right after a push).
- **Downloading results:** Chrome blocks repeated script downloads from `d8j0ntlcm91z4.cloudfront.net`. The working route:
  1. On google.com, add a button that calls `window.open()` on any cloudfront result (the popup joins the tab group).
  2. In the popup, fetch all the files and pack them into one tar.
  3. `postMessage` the tar to `window.opener`, which saves it as a single download to `C:\Users\Admin\Downloads`.
  4. Stage it with `device_stage_files`.

  ChatGPT images download directly as blob links.
- **Editor:** `video-studio/vstudio.py` (spec format is in its header). Hebrew text uses libass + fribidi. Logo at the top, AI label at top-right. Voice and music are mixed, then loudnorm is applied.
- **Transcription:** faster-whisper `large-v3-turbo` (Hugging Face domains allowed since 14 Dec). Decode audio with ffmpeg to f32 first, because PyAV is incompatible.
- **Voice:** Talia (`video_learning.json`) is the approved default. Test other voices, such as a deadpan male narrator, on the animatic before using them.
- **Export:** 1080×1920, under 20 MB for the CDN, **20–30 s** (Matan, 21 Dec 2026; was 15–40 s); the story decides the length inside that range.

## §9 Fix requests (from Rafena Control) — also referred to as "section 0"
For posts in `fix_requested`:
1. Set the post to `fixing`.
2. Copy the recipe to `-v<n+1>/` and apply exactly what Matan asked.
3. Re-render, then run two reviews (Compliance & Hebrew, plus Director).
4. Publish as in §10 with `-v<n+1>` file names, append the old version to `versions`, set `version+1`, close the fix entry with a one-line Hebrew result, and set the status to `fixed`.
5. If it can't be finished, set the post back to `fix_requested` with the reason.

## §10 To Matan's panel — also referred to as "section 7" — (Rafena Control, slug 4fdc8654-4bc6-407d-9334-5d68cd0347c0)
1. Commit the MP4, the cover and the recipe folder (`social/<date>/video-<slug>-v<n>.mp4|.jpg`, `video/<date>/<slug>/`), push, and note the hash H.
2. `videoUrl` = raw GitHub `main` URL (checks only). `videoCdnUrl` = `https://cdn.jsdelivr.net/gh/Matantens/rafena-email-assets@<H>/social/<date>/<file>.mp4` (the URL the publisher uses).
3. Upload the MP4 and cover as artifact assets (`Artifact` publish with `asset:true`) and store their ids as `videoAsset` and `coverAsset`.
4. Write `posts/<date>-vid-<n>` in the same shape as the existing video posts (`net`, `kind:"ריל"`, `isVideo`, URLs, assets, `title`, `caption`, `hashtags`, `link`, `slot`, `goal`, `why`, `design`, `video{…, recipe, script, scriptSource, pronunciation}`, `review{votes, pct, rounds}`, `studio{concept, credits}`, `status:"pending"`, `version`, `versions`, `fixes`, `checks`, `createdAt`). Never overwrite an existing document. One post per network.
5. **YouTube (Matan, 16 Dec 2026):** every finished video also gets a YouTube post, prepared by the YouTube Expert per `social-studio/YOUTUBE.md` (read it completely). Write `posts/<date>-vid-<n>-yt` with `net:"YouTube"`, `kind:"Short"`, the same video URLs/assets, and `youtube{type, title, description, tags, categoryId, madeForKids:false, isAiGenerated, privacy:"public", thumbnailMs, playlist, check:{hook, title, description, thumbnail, compliance, organization}}`. Export the thumbnail frame to `social/<date>/video-<slug>-thumb.jpg` and use it as that post's `imageUrl`.
6. **Slots (Matan, 16 Dec 2026):** a video's `slot` is either the morning window (07:30) or the midday window (13:00) Israel time — never later in the day.
