# RV09 — "You Won't Let Me Pause" (אתם לא נותנים לי לעצור) — AI UGC service review (subscription you control), CBD 10% — script v1, 29 Dec 2026

**Format:** AI UGC, Noa (recurring, locked v1, cream ribbed sweater) films a handheld selfie on a small Tel Aviv balcony on a cold, wet evening (end of the civil year). A second phone lies face down on the balcony table, speaker on: she has been on hold for three days with a meditation app's "retention department". English speech (Seedance native voice), Hebrew subtitles (Fredoka, ראפנא in coral). ~22 s: ~19 s footage + ~3 s end card.
**Insight:** in Israel, cancelling anything means hold music and the retention department (מחלקת שימור). Everyone has lost an afternoon to it.
**Rafena truth (the turn, not the adviser):** a Rafena subscription is paused or changed by you, in your own account, with no phone call (site guide, "איך עובד מנוי בראפנא").
**Running device:** a hold recording, laid in post with a phone-speaker filter, gives her queue number. It goes UP while she gets calmer: 38 → 74 → 112.

## Timed script (six beats)
| # | beat | t | picture | spoken (Noa) / recording | Hebrew subtitle |
|---|---|---|---|---|---|
| 1 | Hook | 0–4 | S1: selfie, Noa wrapped in the sweater, deadpan, glances down at the face-down phone, back to lens. | REC: "Your call is important to us. You are number thirty-eight." NOA: "Day three. Cancelling my *meditation* app." | שיחתך חשובה לנו. / מספרך בתור: 38 // יום שלישי. / מבטלת אפליקציית מדיטציה. |
| 2 | Condition | 4–6 | S1 cont. | "The stress? I can't sleep." | הלחץ? / אני לא ישנה. |
| 3 | Tried | 6–8 | S1 cont., tiny shrug. | "Tried their breathing exercise. It's in the app." REC (under): "…number seventy-four." | ניסיתי את תרגיל הנשימה שלהם. / הוא באפליקציה. // מספרך בתור: 74 |
| 4 | Solution | 8–13 | S2: hard cut, same balcony, she holds the closed CBD 10% box beside her face, angled. | "My Rafena CBD oil? Subscription too. I pause it myself. No calls." | שמן ה-CBD של *ראפנא*? / גם מנוי. / עוצרת לבד. / בלי טלפונים. |
| 5 | After 4 weeks | 13–16 | S3: same balcony, calm, tea mug, box on the table next to the face-down phone. | "Four weeks: calmer. Sleeping." REC: "…number one hundred and twelve." NOA: "Lovely." | *ארבעה שבועות*: / רגועה יותר. ישנה. // מספרך בתור: 112 // מקסים. |
| 6 | Close | 16–19 | S3 cont.: music cuts; tinny agent voice; she smiles serenely to the lens, reaches off-frame, click. | AGENT: "Retention. Why do you want to leave?" NOA: "You won't let me pause." (click) "Rafena." | שימור לקוחות. למה את עוזבת? // אתם לא נותנים לי לעצור. // *ראפנא*. |
| — | End card | 19–22 | Real CBD 10% packshot (box + bottle) composited on the wet balcony table, logo. | (rain, a last bar of hold music fading) | מנוי שעוצרים לבד, באזור האישי. / *ראפנא* |

Noa speaks ~45 words over ~19 s.

## Claims and compliance
- Effect claim "calmer, sleeping" after four weeks (allowed by Matan, 14 Dec). Meta paid may reject; organic safer → noted in `why`. Caption: "המידע אינו ייעוץ רפואי."
- Service fact: pause/change the subscription yourself in your account, no phone call (Rafena site guide). Not "one tap".
- No real app or Israeli company named. No certificate. No adviser.
- AI flag set in the platform; no burned-in AI tag.

## Production plan
- Frames in ChatGPT (free), new chat each, humanised via a JSON prompt: S1 start/end, S2 start/end, S3 start/end, from Noa's locked reference (`refs/noa-bamba-v1.jpg`), balcony, no dog.
- Seedance 2.5 omni_reference 720p 9:16 with start+end frames, Noa ref, real CBD 10% box ref, native audio for her voice + rain ambience only (no music): S1 8 s, S2 5 s, S3 6 s.
- Post (vstudio.py): hold music + recording + agent (TTS, phone-band filter), click, end card, subtitles.
