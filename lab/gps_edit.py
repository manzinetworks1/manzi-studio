"""Edit मम्मी vs GPS from the engine clips.
python lab/gps_edit.py <run1 dir> <run2 dir> <out.mp4>
run1 = engine-gps-film (stills, c01-c04, Pinky cut-ins, w1, GPS voices); run2 = engine-gps-film-2 (g1, c05-c17, w2, w3)."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

A, B, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(REPO, "render", "fonts")
W, H, FPS = 1920, 1080, 24
TMP = os.path.join(os.path.dirname(os.path.abspath(OUT)), "edit_tmp")
os.makedirs(TMP, exist_ok=True)
plan = json.load(open(os.path.join(REPO, "lab", "gps", "plan.json"), encoding="utf-8"))
chain = {c[0]: c for c in plan["chain"]}
pinky = {p[1]: p[2] for p in plan["pinky"]}


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


def font(size, bold=True):
    return ImageFont.truetype(os.path.join(FONTS, "Poppins-Bold.ttf" if bold else "Poppins-Medium.ttf"), size,
                              layout_engine=ImageFont.Layout.RAQM)


def card(path, lines, bg=(0, 0, 0, 255)):
    """lines: [(text, size, colour, y)] centred; transparent background when bg is None."""
    im = Image.new("RGBA", (W, H), bg or (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for text, size, col, y in lines:
        f = font(size)
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, y), text, font=f, fill=col, stroke_width=0 if bg else max(2, size // 18),
               stroke_fill=(0, 0, 0, 255))
    im.save(path)


def norm(src, dst, trim_frames=0, audio="orig", seconds=None, overlay=None):
    """Clip -> 1920x1080 24 fps with 48 kHz stereo; audio orig/hum; optional PNG overlay."""
    vf = f"trim=start_frame={trim_frames},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}"
    ins = ["-i", src]
    if overlay:
        ins += ["-i", overlay]
    fc = f"[0:v]{vf}[v0];" + ("[v0][1:v]overlay=0:0[v]" if overlay else "[v0]null[v]")
    t0 = trim_frames / FPS
    if audio == "orig":
        fc += f";[0:a]aresample=48000,atrim=start={t0},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo[a]"
    else:  # quiet car interior: low rumble + soft traffic instead of AI mumbling
        fc += (";anoisesrc=color=brown:amplitude=0.5:sample_rate=48000,lowpass=f=180,volume=0.35[n1];"
               "anoisesrc=color=pink:amplitude=0.1:sample_rate=48000,bandpass=f=900:width_type=o:w=2,volume=0.05[n2];"
               "[n1][n2]amix=inputs=2:normalize=0,aformat=channel_layouts=stereo[a]")
    run(*ins, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", str(seconds or (dur(src) - t0)), "-c:v", "libx264",
        "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-ar", "48000", dst)


def still(png, dst, seconds, audio_src=None, audio_start=0.0):
    ins = ["-loop", "1", "-framerate", str(FPS), "-t", str(seconds), "-i", png]
    if audio_src:
        ins += ["-i", audio_src]
        fc = (f"[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(audio_start * 1000)}|{int(audio_start * 1000)},"
              f"apad[a]")
    else:
        fc = "anullsrc=r=48000:cl=stereo[a]"
    run(*ins, "-filter_complex", f"[0:v]scale={W}:{H},format=yuv420p[v];{fc}", "-map", "[v]", "-map", "[a]", "-t", str(seconds),
        "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-c:a", "pcm_s16le", dst)


def gps_voice(vid):
    """Best GPS take -> trimmed speech with a phone-speaker sound."""
    out = os.path.join(TMP, f"gv_{vid}.wav")
    run("-i", os.path.join(A, f"v-{vid}_384p.mp4"), "-vn", "-af",
        "aresample=48000,silenceremove=start_periods=1:start_threshold=-38dB,areverse,"
        "silenceremove=start_periods=1:start_threshold=-38dB,areverse,highpass=f=320,lowpass=f=3600,"
        "acompressor=threshold=-18dB:ratio=3,volume=1.6,aformat=channel_layouts=stereo", out)
    return out


parts, voices, subs, t = [], [], [], 0.0
VOICE_AT = {"c13": 0.8}  # start the GPS line once the previous expression has settled


def add(path, text=None, voice=None, voice_at=0.2):
    global t
    d = dur(path)
    if voice:
        voices.append((voice, t + voice_at))
        vd = dur(voice)
        subs.append((t + voice_at, t + voice_at + vd + 0.3, f"GPS: {text}"))
    elif text:
        subs.append((t + 0.1, t + min(d, 3.8), text))
    parts.append(path)
    t += d


def p(name):
    return os.path.join(TMP, name)


# 1. studio card
run("-i", os.path.join(REPO, "render", "assets", "manzi-studio-ident.mp4"), "-vf", f"scale={W}:{H},fps={FPS},format=yuv420p",
    "-af", "aresample=48000,aformat=channel_layouts=stereo", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast",
    "-c:a", "pcm_s16le", p("00_ident.mp4"))
add(p("00_ident.mp4"))
# 2. title over the city shot
card(p("title.png"), [("मम्मी vs GPS", 150, (255, 214, 10, 255), 360), ("लेखन · WRITTEN BY  MANZI", 40, (255, 255, 255, 255), 600)],
     bg=None)
norm(os.path.join(A, "st-ext_544p.mp4"), p("01_title.mp4"), overlay=p("title.png"))
add(p("01_title.mp4"))


INSERT = {"c03", "c16"}  # GPS "rerouting" lines play over the phone close-up (Papa's sigh read as talking)


def seg(cid, src_dir, first):
    kind, who, line = chain[cid][1], chain[cid][2], chain[cid][3]
    out = p(f"{cid}.mp4")
    if cid in INSERT:
        norm(os.path.join(B, "g1_544p.mp4"), out, audio="hum")
        add(out, line, voice=gps_voice(cid), voice_at=0.3)
        return
    norm(os.path.join(src_dir, f"{cid}_544p.mp4"), out, trim_frames=0 if first else 18,
         audio="orig" if kind == "say" or cid == "c06" else "hum")
    if kind == "gps":
        add(out, line, voice=gps_voice(cid), voice_at=VOICE_AT.get(cid, 0.2))
    else:
        add(out, line if kind == "say" else None)


def pin(pid):
    out = p(f"{pid}.mp4")
    norm(os.path.join(A, f"{pid}_544p.mp4"), out)
    add(out, pinky[pid])


for i, cid in enumerate(["c01", "c02", "c03", "c04"]):
    seg(cid, A, i == 0)
norm(os.path.join(B, "st-pinky2_544p.mp4"), p("pk0.mp4"), audio="hum")  # Pinky grinning, silent: hides the fresh start
add(p("pk0.mp4"))
for i, cid in enumerate(["c05", "c06", "c07", "c08", "c09"]):
    seg(cid, B, i == 0)
pin("p1")
for i, cid in enumerate(["c10", "c11", "c12", "c13", "c14"]):
    seg(cid, B, i == 0)
pin("p2")
seg("c15", B, True)
pin("p3")
seg("c16", B, False)
seg("c17", B, False)
norm(os.path.join(A, "w1_544p.mp4"), p("w1.mp4"))
add(p("w1.mp4"))
for wid, line in (("w2", "ये मेहरा जी की शादी नहीं है।"), ("w3", "खाना अच्छा लग रहा है। बैठ जाओ।")):
    norm(os.path.join(B, f"{wid}_544p.mp4"), p(f"{wid}.mp4"), trim_frames=18)
    add(p(f"{wid}.mp4"), line)

# ending: cast card (faces from the family picture), credits, post-credit GPS line, signature, question
fam = Image.open(os.path.join(A, "st-car_frame.png")).convert("RGB")
fw, fh = fam.size
castc = Image.new("RGB", (W, H), (0, 0, 0))
d = ImageDraw.Draw(castc)
for k, (box, name, en) in enumerate((((0.05, 0.12, 0.40, 0.72), "पापा", "RAMESH"), ((0.38, 0.10, 0.62, 0.62), "पिंकी", "PINKY"),
                                     ((0.58, 0.18, 0.95, 0.80), "मम्मी", "SUNITA"))):
    crop = fam.crop((int(box[0] * fw), int(box[1] * fh), int(box[2] * fw), int(box[3] * fh))).resize((480, 560))
    x = 180 + k * 560
    castc.paste(crop, (x, 170))
    for txt, size, y, col in ((name, 64, 760, (255, 214, 10)), (en, 34, 860, (255, 255, 255))):
        f = font(size)
        d.text((x + (480 - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=col)
d.text(((W - d.textlength("और नेविगेशन दीदी की आवाज़", font=font(40))) / 2, 950), "और नेविगेशन दीदी की आवाज़", font=font(40),
       fill=(200, 200, 200))
castc.save(p("cast.png"))
still(p("cast.png"), p("90_cast.mp4"), 4.0)
add(p("90_cast.mp4"))
card(p("credits.png"), [("A MANZI STUDIO FILM", 70, (255, 214, 10, 255), 330), ("लेखन व निर्देशन · WRITTEN & DIRECTED BY  MANZI", 40,
     (255, 255, 255, 255), 480), ("AI video & voices: MiniMax H3", 32, (170, 170, 170, 255), 600)])
still(p("credits.png"), p("91_credits.mp4"), 4.5)
add(p("91_credits.mp4"))
g99 = gps_voice("g99")
card(p("post.png"), [("नेविगेशन दीदी", 54, (255, 214, 10, 255), 420)])
still(p("post.png"), p("92_post.mp4"), dur(g99) + 1.4, audio_src=g99, audio_start=0.5)
subs.append((t + 0.5, t + 0.5 + dur(g99) + 0.4, "GPS: मैडम, अगली बार आप ही चला लेना।"))
parts.append(p("92_post.mp4"))
t += dur(p("92_post.mp4"))
card(p("sign.png"), [("मेरे लिए एक Like तो बनता है…", 64, (255, 255, 255, 255), 400),
                     ("और Subscribe करना मत भूलिए!", 64, (255, 214, 10, 255), 520)])
still(p("sign.png"), p("93_sign.mp4"), 3.5)
add(p("93_sign.mp4"))
card(p("ask.png"), [("आपके घर में GPS कौन है?", 72, (255, 255, 255, 255), 420), ("कमेंट करो!", 60, (255, 214, 10, 255), 560)])
still(p("ask.png"), p("94_ask.mp4"), 4.0)
add(p("94_ask.mp4"))

# join, lay the GPS voices over the picture, burn small subtitles
lst = p("list.txt")
open(lst, "w").write("".join(f"file '{x}'\n" for x in parts))
run("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", p("joined.mkv"))


def ts(s):
    return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"


ass = p("subs.ass")
with open(ass, "w", encoding="utf-8") as f:
    f.write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginV\n"
            "Style: S,Poppins,44,&H00FFFFFF,&H00000000,&H80000000,1,1,3,0,2,48\n\n[Events]\n"
            "Format: Layer, Start, End, Style, Text\n")
    for a, b, txt in subs:
        f.write(f"Dialogue: 0,{ts(a)},{ts(b)},S,{txt}\n")
ins, fc = ["-i", p("joined.mkv")], []
for k, (v, at) in enumerate(voices):
    ins += ["-i", v]
    fc.append(f"[{k + 1}:a]adelay={int(at * 1000)}|{int(at * 1000)}[g{k}]")
mix = "[0:a]" + "".join(f"[g{k}]" for k in range(len(voices)))
fc.append(f"{mix}amix=inputs={len(voices) + 1}:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5[a]")
fc.append(f"[0:v]subtitles={ass}:fontsdir={FONTS}[v]")
run(*ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT)
json.dump({"duration": t, "subs": subs, "voices": [(os.path.basename(v), at) for v, at in voices]},
          open(OUT + ".json", "w"), ensure_ascii=False, indent=1)
print(f"✅ {OUT}  {t:.1f} s")
