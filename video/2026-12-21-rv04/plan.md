# RV04 "עבר טסט" — production plan (steps 3–8), prepared 22 Dec 2026 08:20 IST

**Status:** blocked at step 3. Two Chrome extensions are connected to Matan's account ("Browser 1" and "Browser 2", both Windows) and none is selected for the session, so the scheduled run cannot reach ChatGPT (frames) or the Higgsfield download route (§6). The built-in browser pane is not signed in to ChatGPT, and its downloads open a save dialog nobody can answer. No credits spent. Next run resumes here.

## Budget (quoted 22 Dec, Seedance 2.5 720p 9:16)
| Shot | Beats | Length | Credits |
|---|---|---|---|
| S1 | hook + condition (0–8 s) | 8 s | 56 |
| S2 | tried + solution (8–14 s) | 6 s | 42 |
| S3 | 4 weeks + close (14–19 s) | 5 s | 35 |
| | **total** | 19 s | **133** (17 left for one partial retry) |
Frames: ChatGPT (free). Higgsfield balance at prep: 2,548.35.

## Character — Shiri v1 (to lock from the first approved frame)
See `video-studio/knowledge/characters/shiri.md`.

## Frames (step 3: ChatGPT, new chat per image; step 4: ask ChatGPT for a detailed JSON of the result, add the avoid-list, regenerate from the JSON)
Shared look for all six: 9:16, older-phone documentary realism (iPhone 11 feel), slightly soft, real skin texture and pores, natural imperfect light, ordinary cluttered garage, no cinematic rim light, no orange-teal grade, no heavy background blur. Avoid-list: overly symmetrical features, frozen eyes, glamour or studio lighting, beauty retouching, extra fingers, malformed hands, floating jewellery, heavy film grain, staged set, readable invented text on any bottle or box.

1. **S1 first** — dusk, small garage in an industrial zone, a clamp work lamp is the main light. Shiri (see bible) medium close-up, holds a small amber dropper bottle (real DREAM bottle as reference) up against the lamp between thumb and forefinger, squinting at it like a suspect part. Bottle backlit, closed, label not readable. Car on a lift blurred behind her.
2. **S1 last** — same set-up, she has lowered the bottle to chest height and looks straight into the lens, flat deadpan, one eyebrow slightly up.
3. **S2 first** — same garage, workbench, same lamp. Her finger pushes a plain white unlabeled pill tub toward a grey metal bin at the bench edge. The real DREAM box stands on the bench (reference: dream-10-8cbn-box.png), angled, label not readable at this size.
4. **S2 last** — phone wedged between her shoulder and ear, reading glasses now down on her nose, pencil ticking a long inspection checklist on a clipboard; the DREAM box beside the clipboard.
5. **S3 first** — next morning, the roller door open, low sun pouring in, same garage, she holds a coffee mug, rested and fresh, box on the bench in front of her.
6. **S3 last** — her knuckles tapping the top of the box (closed) twice like a car bonnet, a small satisfied nod, coffee in the other hand.

## Seedance 2.5 (step 5) — omni_reference, 720p, 9:16, start_image + end_image per shot, image_references = Shiri lock + real DREAM bottle/box packshot; native audio
Every prompt states: the bottle and box stay closed the whole shot; nothing is opened, poured or dripped; no text appears; handheld documentary camera close to her, slight natural sway; garage room tone (fluorescent hum, distant street, a compressor ticking), her voice close and dry, light Israeli accent.
- **S1 (8 s):** dialogue exactly: "I've failed four hundred cars, two husbands… and my brother's falafel." (beat, lowers the bottle, looks at camera) "Three a.m., I hear knocking. Not the engine."
- **S2 (6 s):** "Facebook pills? Nobody to ask. Rejected." (the tub drops into the bin with a clank) then, phone on shoulder, ticking the checklist: "This one? An adviser. Answered all forty questions."
- **S3 (5 s):** coffee in hand: "Four weeks of DREAM. No knocking. The falafel? Retest." taps the box twice (two hollow taps) "Rafena. Passed."

## Post (step 6, vstudio.py): subtitles exactly as `script.md` (Fredoka, capb, ראפנא coral, per-shot height off face/box), end card 19–23 s with the real DREAM pack on garage green and the "עבר טסט ✓" sticker, logo, loudnorm. Composite the real packshot wherever the label becomes readable.
## Review (step 7): Art Director, Copywriter, Creative (fresh agents), whisper large-v3-turbo transcript vs script, final scorecard min 90.
## Panel (step 8): posts `2026-12-22-vid-1` (Facebook) and `-vid-2` (Instagram), `pending`, AI flag in `checks`, plus the YouTube Short post per §10.5 (no product/CBD words there).

## Fallback considered and not taken
Higgsfield images (allowed when ChatGPT is unreachable) would cost ~6–16 credits a frame, but the rendered clips still could not be brought back for subtitles and the panel without the Chrome download route, so spending would have stranded footage. The run stopped before any spend.
