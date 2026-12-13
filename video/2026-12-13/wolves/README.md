# 2026-12-13 wolves (Instagram Reel, 24.25 s) — black-humour format set by Matan
Rebuild: `python3 video-studio/vstudio.py video/2026-12-13/wolves/spec.json OUT`
- Script: ChatGPT (chat "כתיבת פרסומת סיבידי", option 3 "Danny"); closing lines dictated by Matan.
- frames/: ChatGPT character frames (s1 first/last, s3 first/last), imported to Higgsfield as start/end images.
- s1–s4.mp4: Higgsfield seedance_2_5 omni_reference 720p (jobs 738ae341, d575f538, ec519416, fa7b29ca); s2/s4 with real packshots cbd-10-bottle / cbd-10-pack as image_references.
- s2crop.mp4 = top crop of s2 (dropper + drop + neck only; the held bottle's label was invented — "30 mL"):
  `ffmpeg -i s2.mp4 -vf "crop=405:720:157:0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6" -an s2crop.mp4`
- s3slow / s4slow: `setpts=1.3*PTS` / `1.57*PTS` + `minterpolate=fps=30:mi_mode=mci`.
- vo1–vo5.mp3: elevenlabs_v4, Talia; silence-trimmed, vo4/vo5 atempo 1.05; vo.mp3 = adelay 250/3900/6750/9750/18000 ms, amix normalize=0.
- music.mp3 = musicA (trailer drums, 0–11.75 s, hard stop at the packshot) + musicB (light pizzicato).
- Matan approved the calming claim for humour videos (13 Dec chat); the reviewer flagged the Meta/MoH risk.
