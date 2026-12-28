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

| 2026-12-14 | Ad01 animatic v1 | Close-up stills made without the portrait ref drifted (different man, different lion) | Always pass the locked portrait + one earlier accepted frame as image_references, even for inserts |
| 2026-12-14 | Ad01 animatic v2 | "מקומה 7?" rendered as "?7" under RTL (libass/fribidi) | Spell numbers as words or keep digits away from end punctuation in Hebrew on-screen text |
| 2026-12-14 | vstudio logo | Overlaying a single PNG with enable= showed nothing | Use `-loop 1` on the logo input with `shortest=1` |
| 2026-12-17 | savanna scene 2 mix | Narrator inaudible under the music | Voice was about 14 dB below the music | Transcribe the final mix, not only the voice file |
| 2026-12-17 | savanna scene 2 | Subtitle covered the prop that carries the joke | Fixed subtitle height | Check each subtitle against the key prop and move it per line |

## Matan's verdict on Ad01 animatic v2 (15 Dec 2026): "the opposite of what we need"
| Issue | Rule from now on |
|---|---|
| Showed a slideshow of stills | Never show Matan stills as a video. Stills are only references and start frames. Everything he sees moves: real image-to-video shots. |
| Sound not connected to the picture | Sound is made per shot and in sync with the picture: native model audio (Veo 3.1) or foley timed to the action. No generic SFX/music bed laid over stills. |
| Hebrew pronunciation wrong (ElevenLabs + niqqud) | No Hebrew TTS goes to Matan unless it passes a native listen. Prefer a real human voice (Matan's recording, optionally voice-changed) or a cloned voice. Check with whisper large-v3-turbo, never "small". |
| Text looks cheap and monotonous | No subtitle boxes. Designed, animated typography in the brand style, built as part of the shot (kinetic type, timing to the voice). |
| 2026-12-21 | UGC 01 v2 S2 | Model added an unasked action: dripping dark oil from a closed bottle onto a treat | Dialogue mentioned 'drops on his treat' | When the line describes an action, state in the prompt that it is NOT performed (bottle stays closed, presented only); Matan: never show dripping |
| 2026-12-21 | UGC 01 v2 S3 | Presenter's hair and the dog's coat drifted in a shot with only image_references | No start_image; new setting (walking) | Use a start_image built from the locked character in that setting, pass the character ref too, and spell out hair length and the dog's grey muzzle |
| 2026-12-21 | downloads | Chrome blocked repeat downloads even from the opener page (google.com) after the first | multi-download protection is per site | Use one tar per session, or a fresh opener site (wikipedia.org) for the next file |
| 2026-12-21 | vstudio subtitles | A coloured (highlighted) word scrambled Hebrew word order and dropped spaces | libass restarts bidi at every override tag and lays the pieces left to right; edge spaces are dropped | ass_text() now emits highlighted lines as pieces in reverse order, each RLE-wrapped, with no-break spaces at the edges; avoid mixing an English word and a highlight in one line when possible |
| 2026-12-22 | daily run (RV04 step 3) | Chrome tools refused: two Chrome extensions connected (Browser 1, Browser 2), none selected for the session; built-in browser pane not signed in to ChatGPT and its downloads open a save dialog | browser selection needs a person | Keep one Chrome extension connected (or rename/disconnect the other) so scheduled runs can reach ChatGPT and the Higgsfield download route; stop before spending credits |
| 2026-12-23 | RV05 Hebrew S1-S3 (Seedance 2.5 native audio) | Hebrew speech unintelligible and about 3x normal speed (Matan: "could not understand anything") | Seedance native audio cannot speak Hebrew; ~18 words in 7 s with niqqud did not help | Never use Seedance native audio for Hebrew speech. Hebrew voice + lip-sync goes through HeyGen (Matan has credits) or a tested Hebrew TTS + lip-sync, tested on one short line before a full render |
| 2026-12-23 | RV05 Hebrew (Matan's verdict: "far from what I need") | 1) a female-sounding voice on a male character; 2) Hebrew unintelligible (Seedance); 3) script quality low; 4) nothing usable | 1) voice chosen by name without anyone listening (the studio cannot hear audio); 2) 140 credits rendered before a one-line Hebrew test; 3) agent copywriter + agent challenger scoring their own Hebrew comedy | Never pick a voice nobody has listened to: Matan (or a native listener) approves the voice from a sample first. Always test one short line before any full render. Scripts: agent scores are not proof of quality; until Matan says otherwise, a script needs his OK or a reference he chose. |
| 2026-12-28 | RV08 step 2 (third run in a row stopped at the gate) | Cold Challengers: 62.5 (forecaster) and 72.25 (Shiri "The Catch"); 8 cold scores 62–77 across RV06–RV08 | Every concept turned on the adviser; the "job jargon review" engine repeated; the studio's own comedy plateaus below 85 | Next concept rounds must use a non-adviser Rafena truth as the turn and a different mechanism (chain of consequences, wide reveal, dramatic irony); prefer a premise or reference Matan chose |
