# 2026-12-13 wolves v2 (Instagram Reel, 24.5 s) — re-made after Matan's notes
Matan on v1: text over the start, no tension/mystery, rewrite the script; no dropper section; only the last scene shows a Rafena bottle, inside the same world.
Rebuild: `python3 video-studio/vstudio.py video/2026-12-13/wolves-v2/spec.json OUT`
- Script: ChatGPT chat "כתיבת פרסומת ראפנא" (option 1 "דני לא הגיע הביתה"); punchline by Matan.
- frames/A–F: ChatGPT character frames (A/B s1 start/end, C s2 start, D/E s3 start/end, F empty-clearing plate used as location reference for s4).
- s1–s4.mp4: seedance_2_5 omni_reference 720p (jobs 2b8a6230, 4d63bdc2, 80c60b1d, 03a73d31).
- s4fix.mp4: the bottle in s4 had invented small text on its label, so the real packshot (social-studio/products/cbd-10-bottle.png) is composited on every frame (keyframed size/position, backlit grade, warm rim, grain, contact shadow, snow over the base). s4slow = s4fix setpts 1.5 + minterpolate.
- vo.mp3: vo1t ("לדני היה יום מלחיץ", 6.6 s) + vo-punch (Matan's line from v1, atempo 1.05, 14.5 s).
- music.mp3: musicT (suspense) + sfx (mirelo: breathing, snow, wolves) 0–14 s with a hard cut, then musicE (quiet piano) at 0.35.
