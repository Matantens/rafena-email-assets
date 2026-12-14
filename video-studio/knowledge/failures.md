# Known failures and their fixes (check before every render)

| Date | Where | Failure | Cause | Fix / prevention |
|---|---|---|---|---|
| 2026-12-10 | golden-drop s2 | Invented label on a bottle held by a person at mid-distance | seedance redraws small labels | Keep held bottles small or angled, or crop them out; let macro/hero shots carry the label |
| 2026-12-13 | wolves v1 s2 | Bottle in a hand macro: "30 mL", made-up text under CBD OIL | same | Top-crop to dropper + neck only; better: composite the real packshot |
| 2026-12-13 | wolves v2 s4 | In-scene bottle: garbled small text under CBD OIL | same | Composite the real packshot on every frame (wolves-v2 README); budget no retries for label accuracy, plan compositing from the start |
| 2026-12-13 | wolves v1 hero | Studio packshot felt like a different film | creative: separate section | Product lives inside the story world (Matan) |
| 2026-12-13 | wolves v1 | On-screen hook box covered the opening picture | creative | No text over the opening unless the idea needs it |
| 2026-12-13 | wolves v1/v2 | Brand-swappable idea, effect-claim punchline | concept skipped insight + brand-fit gate | Stage 2 gate: product must be the joke or the solution |
| 2026-12-13 | downloads | Chrome blocked repeated script downloads from Higgsfield CDN | Chrome multiple-download protection | Popup + postMessage + one tar (VIDEO_STUDIO §6) |
| 2026-12-13 | ChatGPT | Generated images are virtualised in the chat DOM; fetch order not chronological | lazy rendering | Scroll the chat container, collect blobs with their y-position, sort by y |
| 2026-12-13 | ChatGPT | Pending "which image do you prefer" card blocks the composer | ChatGPT A/B test | Click a choice or start a new chat |
| 2026-12-13 | TikTok | Video pages stopped loading after ~12 quick visits | rate limiting | Space out visits; read stats from `__UNIVERSAL_DATA_FOR_REHYDRATION__` |
| 2026-12-14 | transcription | faster-whisper + PyAV `metadata_errors` error | version mismatch | Decode with ffmpeg to 16 kHz f32 and pass the array |
