"""Rafena video studio renderer: turns a shot list into a finished 9:16 short video.

Usage: python3 vstudio.py spec.json OUT_DIR

spec = {
  "id": "2026-12-05-reel",                 # file names: OUT/<id>.mp4, <id>-cover.jpg, <id>-sheet.jpg, <id>-report.json
  "shots": [                               # played in order with hard cuts
    {"src": "path/to/image.jpg|clip.mp4",  # still (animated) or video clip (trimmed, muted)
     "seconds": 2.4,
     "motion": "in|out|left|right|up|down|none",   # stills only (slow push / pan)
     "start": 0.0,                         # video clips: where to start in the source
     "text": "שורה על המסך",               # optional on-screen line (Hebrew, \n allowed)
     "style": "hook|line|big|cta|note",    # look of the on-screen text (default line)
     "pos": "top|middle|lower",            # where it sits inside the safe zone (default by style)
     "size": 84,                           # optional font size override for this shot's text
     "y": 300}                             # optional exact vertical centre of the text (overrides pos)
  ],
  "captions": [{"start": 0.2, "end": 1.9, "text": "...", "x": 760, "y": 1250, "size": 52}],   # optional, synced to the voice; x/y/size optional per line
  "voice": "vo.mp3" | null,  "music": "music.mp3" | null,
  "musicVolume": 0.22,                     # music level under a voice (alone it plays at 0.8)
  "logo": "ivory|ink|none",                # small Rafena logo, top-left (default ivory)
  "label": "נוצר בעזרת AI" | "",           # tiny disclosure line at the bottom of the safe zone
  "labelPos": "bottom" | "top"             # optional: "top" = top-right corner, clear of products at the bottom
}
All text is typeset here (libass + fribidi, Rafena fonts), never inside generated footage.
Safe zone for Reels/TikTok UI: text stays between y=230 and y=1440 and x 90..930.
"""
import json, os, pathlib, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
FONTS = HERE / "fonts"
W, H, FPS = 1080, 1920, 30
FF = os.environ.get("FFMPEG", "ffmpeg")
FP = os.environ.get("FFPROBE", "ffprobe")
VIDEO_EXT = {".mp4", ".mov", ".webm", ".mkv", ".m4v"}


def run(args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"command failed: {' '.join(map(str, args[:6]))} ...\n{r.stderr[-2000:]}")
    return r.stdout


def probe(path):
    return json.loads(run([FP, "-v", "error", "-show_entries",
                           "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate",
                           "-of", "json", str(path)]))


def still_clip(src, sec, motion, out):
    n = max(1, round(sec * FPS))
    # work on a 2x canvas so the slow push is smooth (no zoompan jitter)
    pre = f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},setsar=1"
    z = {"in": "1+0.10*on/{n}", "out": "1.10-0.10*on/{n}"}.get(motion, "1.08" if motion in ("left", "right", "up", "down") else "1")
    z = z.format(n=n)
    cx, cy = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    if motion == "left":
        cx = f"(iw-iw/zoom)*(1-on/{n})"
    elif motion == "right":
        cx = f"(iw-iw/zoom)*(on/{n})"
    elif motion == "up":
        cy = f"(ih-ih/zoom)*(1-on/{n})"
    elif motion == "down":
        cy = f"(ih-ih/zoom)*(on/{n})"
    vf = f"{pre},zoompan=z='{z}':x='{cx}':y='{cy}':d={n}:s={W}x{H}:fps={FPS},format=yuv420p"
    run([FF, "-hide_banner", "-nostdin", "-y", "-loop", "1", "-i", str(src), "-vf", vf, "-frames:v", str(n),
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-an", str(out)])


def video_clip(src, sec, start, out):
    vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS},format=yuv420p"
    run([FF, "-hide_banner", "-nostdin", "-y", "-ss", str(start or 0), "-i", str(src), "-t", str(sec), "-vf", vf,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-an", str(out)])


def ts(t):
    t = max(0, t)
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass_text(s, hl=None):
    # *word* marks a highlighted word (brand colour), e.g. *ראפנא*.
    # libass restarts bidi at every override tag and lays the pieces out left to right, so a highlighted
    # Hebrew line is split into pieces (plain / highlighted), the pieces are emitted in reverse order,
    # and each piece is wrapped in RLE..PDF so its own words stay right-to-left (verified 21 Dec 2026).
    import re
    lines = str(s).replace("\\", "").replace("{", "(").replace("}", ")").split("\n")
    out = []
    for ln in lines:
        if not (hl and "*" in ln):
            out.append("\u202b" + ln.replace("*", "") + "\u202c")
            continue
        pieces = [(k % 2 == 1, t) for k, t in enumerate(ln.split("*")) if t]
        txt = ""
        # spaces at piece edges are dropped by libass: make them no-break spaces
        pieces = [(h, re.sub(r"^ +", "\u00a0", re.sub(r" +$", "\u00a0", t))) for h, t in pieces]
        for is_hl, t in reversed(pieces):
            col = hl if is_hl else IVORY
            txt += "{\\c" + col + "}" + "\u202b" + t + "\u202c"
        out.append(txt + "{\\c" + IVORY + "}")
    return "\\N".join(out)


# ASS colours are &HAABBGGRR
INK, IVORY, CITRUS, CORAL, LAV = "&H003C2224", "&H00F0F8FF", "&H009AF2DD", "&H004F68FF", "&H00F6E2E9"
HILITE = {"coral": CORAL, "citrus": CITRUS, "lavender": LAV}
STYLES = {
    #        font, size, primary, outline/box colour, borderstyle, outline, shadow, default pos
    "hook": ("Fredoka", 104, INK, CITRUS, 3, 22, 0, "top"),
    "big":  ("Fredoka", 128, IVORY, INK, 1, 7, 4, "middle"),
    "line": ("Rubik", 68, INK, IVORY, 3, 18, 0, "lower"),
    "cta":  ("Fredoka", 84, INK, CITRUS, 3, 24, 0, "middle"),
    "note": ("Rubik", 40, IVORY, INK, 3, 10, 0, "lower"),
    "cap":  ("Rubik", 58, IVORY, INK, 1, 6, 2, "lower"),
    "capb": ("Fredoka", 92, IVORY, INK, 1, 7, 3, "lower"),   # brand subtitles (Matan, 21 Dec 2026): Fredoka, big, centred
}
POS_Y = {"top": 380, "middle": 860, "lower": 1300}


def build_ass(spec, starts, path):
    head = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0",
            "ScaledBorderAndShadow: yes", "", "[V4+ Styles]",
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
            "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
            "MarginR, MarginV, Encoding"]
    for name, (font, size, prim, box, bs, ol, sh, _) in STYLES.items():
        bold = -1 if font == "Rubik" and name in ("line", "cap", "note") else 0
        head.append(f"Style: {name},{font},{size},{prim},{prim},{box},{box},{bold},0,0,0,100,100,0,0,{bs},{ol},{sh},5,90,150,0,1")
    head += ["", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    ev = []
    for i, shot in enumerate(spec["shots"]):
        if not shot.get("text"):
            continue
        st = shot.get("style", "line") if shot.get("style", "line") in STYLES else "line"
        y = int(shot["y"]) if shot.get("y") else POS_Y.get(shot.get("pos") or STYLES[st][7], 1300)  # "y": exact centre line (230..1440)
        t0, t1 = starts[i], starts[i] + shot["seconds"]
        pop = r"\fscx70\fscy70\t(0,140,\fscx106\fscy106)\t(140,230,\fscx100\fscy100)" if st in ("hook", "big", "cta") else r"\fad(120,0)"
        if shot.get("size"):  # optional per-shot font size override
            pop = f"\\fs{int(shot['size'])}" + pop
        ev.append(f"Dialogue: 1,{ts(t0 + 0.04)},{ts(t1 - 0.02)},{st},,0,0,0,,{{\\an5\\pos({W//2 - 30},{y}){pop}}}{ass_text(shot['text'])}")
    for c in spec.get("captions") or []:
        cx, cy = int(c.get("x", W // 2 - 30)), int(c.get("y", 1360))  # optional per-caption position (keep clear of faces/products)
        fs = f"\\fs{int(c['size'])}" if c.get("size") else ""
        cst = spec.get("captionStyle", "cap")
        anim = r"\fscx82\fscy82\t(0,110,\fscx104\fscy104)\t(110,190,\fscx100\fscy100)\fad(60,80)" if cst == "capb" else r"\fad(80,60)"
        hl = HILITE.get(spec.get("highlightColor", "coral"), CORAL)
        ev.append(f"Dialogue: 2,{ts(c['start'])},{ts(c['end'])},{cst},,0,0,0,,{{\\an5\\pos({cx},{cy}){fs}{anim}}}{ass_text(c['text'], hl)}")
    if spec.get("label"):
        total = starts[-1] + spec["shots"][-1]["seconds"]
        # bottom-right corner of the safe zone, so the disclosure never sits on the product label
        # "labelPos": "top" puts it top-right instead (use when the product sits at the bottom of the frame)
        lp = "\\an9\\pos(925,240)" if spec.get("labelPos") == "top" else "\\an3\\pos(925,1440)"
        ev.append(f"Dialogue: 0,{ts(0)},{ts(total)},note,,0,0,0,,{{{lp}\\alpha&H40&\\fs28}}{ass_text(spec['label'])}")
    pathlib.Path(path).write_text("\n".join(head + ev) + "\n", encoding="utf-8")


def main(spec_path, out_dir):
    spec = json.load(open(spec_path, encoding="utf-8"))
    base = pathlib.Path(spec_path).resolve().parent
    out = pathlib.Path(out_dir).resolve(); out.mkdir(parents=True, exist_ok=True)
    work = out / f"_work-{spec['id']}"
    shutil.rmtree(work, ignore_errors=True); work.mkdir()
    rel = lambda p: (base / p) if p and not os.path.isabs(p) else (pathlib.Path(p) if p else None)

    clips, starts, t = [], [], 0.0
    for i, shot in enumerate(spec["shots"]):
        src = rel(shot["src"]); sec = float(shot["seconds"])
        if not src.exists():
            raise SystemExit(f"shot {i+1}: source not found: {src}")
        c = work / f"shot-{i+1:02d}.mp4"
        if src.suffix.lower() in VIDEO_EXT:
            video_clip(src, sec, shot.get("start", 0), c)
        else:
            still_clip(src, sec, shot.get("motion", "in"), c)
        clips.append(c); starts.append(t); t += sec
    total = t
    (work / "list.txt").write_text("".join(f"file '{c.as_posix()}'\n" for c in clips))
    joined = work / "joined.mp4"
    run([FF, "-hide_banner", "-nostdin", "-y", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"), "-c", "copy", str(joined)])

    ass = work / "text.ass"; build_ass(spec, starts, ass)
    logo = spec.get("logo", "ivory")
    inputs = ["-i", str(joined)]
    vchain = f"[0:v]subtitles=filename='{ass.as_posix()}':fontsdir='{FONTS.as_posix()}'[v1]"
    last = "v1"
    if logo in ("ivory", "ink"):
        lp = work / "logo.png"
        run(["rsvg-convert", "-h", "78", "-o", str(lp), str(HERE.parent / "social-studio" / f"logo-{logo}.svg")])
        inputs += ["-i", str(lp)]
        vchain += f";[{last}][1:v]overlay=x=86:y=150[v2]"; last = "v2"

    # audio: music bed (+ voice), loudness -14 LUFS, fades
    a_in = len(inputs) // 2
    voice, music = rel(spec.get("voice")), rel(spec.get("music"))
    achain = ""
    if voice and music:
        inputs += ["-i", str(voice), "-i", str(music)]
        mv = spec.get("musicVolume", 0.22)
        achain = (f";[{a_in}:a]aresample=48000,apad[vo];[{a_in+1}:a]aresample=48000,volume={mv},afade=t=out:st={max(0,total-1.2)}:d=1.2[mu];"
                  f"[vo][mu]amix=inputs=2:duration=longest:normalize=0,atrim=0:{total},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    elif voice or music:
        src = voice or music
        inputs += ["-i", str(src)]
        vol = 1.0 if voice else 0.8
        achain = (f";[{a_in}:a]aresample=48000,volume={vol},apad,atrim=0:{total},afade=t=out:st={max(0,total-1.2)}:d=1.2,"
                  f"loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    else:
        inputs += ["-f", "lavfi", "-t", str(total), "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"]
        achain = f";[{a_in}:a]anull[a]"

    final = out / f"{spec['id']}.mp4"
    run([FF, "-hide_banner", "-nostdin", "-y", *inputs, "-filter_complex", vchain + achain,
         "-map", f"[{last}]", "-map", "[a]", "-t", str(total),
         "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "8M", "-bufsize", "12M",
         "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS),
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(final)])

    # cover = the hook moment; contact sheet = one frame every second for the review board
    cover = out / f"{spec['id']}-cover.jpg"
    run([FF, "-hide_banner", "-nostdin", "-y", "-ss", str(min(0.6, total / 2)), "-i", str(final), "-frames:v", "1", "-q:v", "3", str(cover)])
    sheet = out / f"{spec['id']}-sheet.jpg"
    cols = 6; rows = max(1, -(-int(total) // cols))
    run([FF, "-hide_banner", "-nostdin", "-y", "-i", str(final), "-vf",
         f"fps=1,scale=270:480,tile={cols}x{rows}:padding=6:color=white", "-frames:v", "1", "-q:v", "4", str(sheet)])
    info = probe(final)
    report = {"id": spec["id"], "seconds": round(float(info["format"]["duration"]), 2),
              "bytes": int(info["format"]["size"]), "streams": info["streams"], "shots": len(clips),
              "cuts_at": [round(s, 2) for s in starts[1:]], "files": [final.name, cover.name, sheet.name]}
    (out / f"{spec['id']}-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1))
    shutil.rmtree(work, ignore_errors=True)
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
