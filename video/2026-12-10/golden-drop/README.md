# 2026-12-10 golden-drop (Instagram Reel, 17.6 s)
Rebuild: `python3 video-studio/vstudio.py video/2026-12-10/golden-drop/spec.json OUT`
- s1–s4.mp4: Higgsfield seedance_2_5 omni_reference, 720p, 5 s, real packshots cbd-10-bottle / cbd-10-pack as image_references
  (jobs 4b251575, 8ef7fd39, d255d098, 5330f612).
- s2b.mp4 = first 1.35 s of s2.mp4 (before the bottle comes up: its label was invented in that clip), cropped 1.35x top-anchored, slowed 2x:
  `ffmpeg -t 1.35 -i s2.mp4 -vf "crop=iw/1.35:ih/1.35:(iw-iw/1.35)/2:0,scale=720:1280,setpts=2*PTS,minterpolate=fps=30:mi_mode=mci" -an s2b.mp4`
- vo1–vo4.mp3: elevenlabs_v4, voice Talia; vo.mp3 = lines laid on the cuts:
  `adelay 300 / 5100 / 8000 / 13100 ms, amix normalize=0`
- music.mp3: elevenlabs_music_v2_5, 22 s instrumental.
- Trend: https://www.tiktok.com/@zlata_yong/video/7713557308629945606 (207.8K views) — hook mechanic and pacing only.
