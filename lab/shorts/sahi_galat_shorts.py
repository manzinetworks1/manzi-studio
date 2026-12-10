"""Shorts for कानूनन सही या गलत? भाग 1: scene parts as a 16:9 strip on a blurred background with a title,
card parts as full-screen upright animated cards (timed to the narration like the long video), Hindi captions
(RAQM), 3.5 s ending with the arrow to the related-video chip."""
import json, os, subprocess, sys, shutil
sys.path.insert(0, "/home/claude/manzi-studio/landmark"); sys.path.insert(0, "/home/claude/manzi-studio/pipeline")
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import motion
SRC = "/home/claude/sg/final2/kanoonan-sahi-ya-galat-1.mp4"
SRT = "/home/claude/sg/final2/kanoonan-sahi-ya-galat-1.hi.srt"
FD = "/home/claude/manzi-studio/render/fonts/"
ARROW = "/home/claude/manzi-studio/lab/shorts/arrow.png"
ST = json.load(open("/home/claude/manzi-studio/landmark/cases/kanoonan-sahi-ya-galat-1/story.json", encoding="utf-8"))
BEATS = {b["id"]: b for b in ST["beats"]}
FPS = 30
def font(w, s): return ImageFont.truetype(FD + f"Poppins-{w}.ttf", s, layout_engine=ImageFont.Layout.RAQM)
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def secs(x): h, m, s = x.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
CUES = []
for blk in open(SRT, encoding="utf-8").read().strip().split("\n\n"):
    l = blk.split("\n"); a, b = [secs(x.strip()) for x in l[1].split("-->")]; CUES.append((a, b, " ".join(l[2:])))
ENC = ["-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS)]

def card_clip(bid, c0, c1, out):
    """Upright animated card for the long video's card span c0..c1 (seconds in the long video)."""
    times = [(t, max(0, a - c0), b - c0) for a, b, t in CUES if a >= c0 - 0.05 and b <= c1 + 0.05]
    js, _, _ = motion.plan(BEATS[bid]["card"], times, True)
    fdir = out + "_f"
    motion.record([(BEATS[bid]["card"], ST["case"], BEATS[bid]["chapter"], times, c1 - c0, fdir, True, js)], FPS)
    ff("-framerate", str(FPS), "-i", f"{fdir}/f%05d.jpg", "-t", f"{c1 - c0:.3f}", "-vf", "scale=1080:1920,setsar=1", *ENC, out)
    shutil.rmtree(fdir, ignore_errors=True)

def make(cfg):
    n = cfg["n"]; d = f"/home/claude/sg/pk/sh{n}{SUF}"; os.makedirs(d, exist_ok=True); os.chdir(d)
    q0, v0, v1 = cfg["q"], cfg["v"], cfg["end"]
    if not os.path.exists("q.mp4"): card_clip(f"q{n}", q0, v0, "q.mp4")
    if not os.path.exists("v.mp4"): card_clip(f"v{n}", v0, v1, "v.mp4")
    # title for scene parts
    im = Image.new("RGBA", (1080, 1920)); dr = ImageDraw.Draw(im); tf = font("Bold", 70)
    if cfg.get("crops"):
        for yy in range(1150, 1920): dr.line([(0, yy), (1080, yy)], fill=(0, 0, 0, int(185 * min(1, (yy - 1150) / 300))))
    for k, (ln, col) in enumerate([(cfg["t1"], "white"), (cfg["t2"], "#FFD54A")]):
        ty = (1290 if cfg.get("crops") else 260) + k * 105
        dr.text((540, ty), ln, font=tf, fill=col, stroke_width=6, stroke_fill="black", anchor="ma")
    im.save("title.png")
    # visual pieces in order
    pieces = []
    for a, b in cfg["segs"]:
        cuts = [c[0] for c in cfg.get("crops", [])]
        bounds = sorted({a, b, *[x for x in (q0, v0, *cuts) if a < x < b]})
        for s, e in zip(bounds, bounds[1:]):
            p = f"p{len(pieces):02d}.mp4"
            if s >= v0:   ff("-ss", f"{s - v0:.3f}", "-t", f"{e - s:.3f}", "-i", "v.mp4", *ENC, "-an", p)
            elif s >= q0: ff("-ss", f"{s - q0:.3f}", "-t", f"{e - s:.3f}", "-i", "q.mp4", *ENC, "-an", p)
            else:
                if cfg.get("crops"):   # full screen: a 9:16 window of the 16:9 picture, on the key person
                    cx = [c[1] for c in cfg["crops"] if c[0] <= s + 0.01][-1]
                    x0 = max(0, min(1920 - 608, int(cx - 304)))
                    ff("-ss", f"{s:.3f}", "-t", f"{e - s:.3f}", "-i", SRC, "-i", "title.png", "-filter_complex",
                       f"[0:v]fps=30,crop=608:1080:{x0}:0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.9:3:3:0,eq=saturation=1.08[s];"
                       "[s][1:v]overlay=0:0,setsar=1", *ENC, "-an", p)
                else:
                    ff("-ss", f"{s:.3f}", "-t", f"{e - s:.3f}", "-i", SRC, "-i", "title.png", "-filter_complex",
                       "[0:v]fps=30,split[x][y];[x]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.18[bg];"
                       "[y]scale=1080:608[fg];[bg][fg]overlay=0:560[s];[s][1:v]overlay=0:0,setsar=1", *ENC, "-an", p)
            pieces.append((p, e - s, s >= q0))
    open("list.txt", "w").write("".join(f"file '{p}'\n" for p, _, _ in pieces))
    ff("-f", "concat", "-safe", "0", "-i", "list.txt", "-c", "copy", "vis.mp4")
    # sound: the long video's sound for the same spans, soft at the joins
    ins, fc = [], []
    for k, (a, b) in enumerate(cfg["segs"]):
        ins += ["-ss", str(a), "-t", str(b - a), "-i", SRC]
        fc.append(f"[{k}:a]asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.06,afade=t=out:st={b - a - 0.08:.2f}:d=0.08[a{k}]")
    fc.append("".join(f"[a{k}]" for k in range(len(cfg["segs"]))) + f"concat=n={len(cfg['segs'])}:v=0:a=1[a]")
    ff(*ins, "-filter_complex", ";".join(fc), "-map", "[a]", "-c:a", "pcm_s16le", "aud.wav")
    body = sum(b - a for a, b in cfg["segs"])
    # captions, re-timed; under the strip for scenes, low on the screen for cards
    capf = font("Medium", 46); ev, off = [], 0.0
    for a, b in cfg["segs"]:
        for ca, cb, txt in CUES:
            if cb <= a + 0.05 or ca >= b - 0.05: continue
            ca, cb = max(ca, a), min(cb, b); w = txt.split(); m = max(1, round(len(w) / 4)); sz = -(-len(w) // m)
            ch = [" ".join(w[i:i + sz]) for i in range(0, len(w), sz)]; tot = sum(len(c) for c in ch); t = ca
            for c in ch:
                du = (cb - ca) * len(c) / tot; ev.append((t - a + off, t + du - a + off, c, t >= q0)); t += du
        off += b - a
    fc, ins, last = [], ["-i", "vis.mp4", "-i", "aud.wav"], "0:v"
    for i, (s, e, c, on_card) in enumerate(ev):
        im = Image.new("RGBA", (1080, 1920)); dr = ImageDraw.Draw(im)
        dr.text((540, 1560 if on_card else (1560 if cfg.get("crops") else 1240)), c, font=capf, fill="white", stroke_width=4, stroke_fill="black", anchor="ma")
        im.save(f"cap{i:02d}.png"); ins += ["-i", f"cap{i:02d}.png"]
        fc.append(f"[{last}][{i + 2}:v]overlay=0:0:enable='between(t,{s:.2f},{e - 0.02:.2f})'[c{i}]"); last = f"c{i}"
    # where the question card and the count sit in the Short
    off = 0.0; qs = cs = None
    for a, b in cfg["segs"]:
        if a <= q0 < b: qs = q0 - a + off
        if a <= cfg["count"][0] < b: cs = cfg["count"][0] - a + off
        off += b - a
    qe = qs + (v0 - q0); cd = cfg["count"][1] - cfg["count"][0]
    os.makedirs("cd", exist_ok=True)
    hf, nf = font("Bold", 64), font("Bold", 330)
    nfr = int(round((qe - qs) * FPS))
    for j in range(nfr):
        t = qs + j / FPS
        im = Image.new("RGBA", (1080, 1920)); dr = ImageDraw.Draw(im)
        dr.text((540, 1090), "कमेंट करो: सही या गलत?", font=hf, fill="#FFD54A", stroke_width=6, stroke_fill="black", anchor="ma")
        if cs <= t < cs + cd:
            k = int((t - cs) / (cd / 3)); u = (t - cs) - k * cd / 3
            sc = 1.0 + 0.6 * max(0.0, 1 - u / 0.15)
            f2 = font("Bold", int(330 * sc))
            dr.text((540, 1350), "321"[min(k, 2)], font=f2, fill="white", stroke_width=14, stroke_fill="#E53935", anchor="mm")
        im.save(f"cd/{j:04d}.png")
    ins += ["-framerate", str(FPS), "-itsoffset", f"{qs:.3f}", "-i", "cd/%04d.png"]
    k_in = len(ev) + 2
    fc.append(f"[{last}][{k_in}:v]overlay=0:0:eof_action=pass:enable='between(t,{qs:.2f},{qe - 0.02:.2f})'[cdv]"); last = "cdv"
    fc.append(f"[1:a]afade=t=out:st={body - 0.4:.2f}:d=0.4[ca]")
    ff(*ins, "-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "[ca]", *ENC, "-c:a", "aac", "-ar", "48000", "-ac", "2", "body.mp4")
    # ending
    ff("-ss", str(cfg["segs"][0][0] + 2), "-i", SRC, "-frames:v", "1", "-vf", "scale=-2:1920,crop=1080:1920", "endsrc.png")
    bg = Image.open("endsrc.png").convert("RGB").filter(ImageFilter.GaussianBlur(28)); bg = Image.eval(bg, lambda v: int(v * .45))
    dr = ImageDraw.Draw(bg)
    for ln, f, y, col in [("पूरा वीडियो देखें", font("Bold", 92), 900, "white"), ("बाक़ी 5 स्थितियाँ भी", font("Medium", 54), 1030, "white"),
                          ("नीचे दिए वीडियो पर टैप करें", font("Medium", 50), 1120, "#FFD54A")]:
        dr.text((540, y), ln, font=f, fill=col, stroke_width=5, stroke_fill="black", anchor="ma")
    bg.save("end_bg.png")
    ff("-loop", "1", "-t", "3.5", "-i", "end_bg.png", "-loop", "1", "-t", "3.5", "-i", ARROW, "-f", "lavfi", "-t", "3.5",
       "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex",
       "[0:v]fps=30,format=yuv420p[b];[b][1:v]overlay=x=300:y='1300+40*abs(sin(2*PI*1.6*t))',setsar=1[v]",
       "-map", "[v]", "-map", "2:a", *ENC, "-c:a", "aac", "-ar", "48000", "-ac", "2", "end.mp4")
    ff("-i", "body.mp4", "-i", "end.mp4", "-filter_complex", "[0:v]setsar=1[p];[1:v]setsar=1[q];[p][0:a][q][1:a]concat=n=2:v=1:a=1[v][a]",
       "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k",
       "-movflags", "+faststart", cfg["out"])
    print(n, round(body + 3.5, 1), "s", len(ev), "captions")

C = {1: dict(segs=[[38.0, 58.51], [58.51, 75.68], [83.20, 89.99]], q=52.846, v=58.512, end=89.991, t1="सर्विस चार्ज", t2="देना ज़रूरी है?"),
     2: dict(segs=[[96.0, 115.40], [115.40, 125.42], [125.42, 137.82]], q=108.003, v=115.403, end=137.815, t1="ठंडी बोतल के लिए", t2="MRP से ₹5 ज़्यादा?"),
     3: dict(segs=[[142.6, 160.73], [160.73, 172.32], [179.89, 188.15]], q=153.329, v=160.729, end=188.145, t1="रेस्टोरेंट में", t2="MRP से ज़्यादा दाम?"),
     4: dict(segs=[[194.8, 211.45], [211.45, 225.94], [232.63, 239.62]], q=204.049, v=211.449, end=239.615, t1="इस्तीफ़े के बाद सैलरी", t2="45 दिन बाद?"),
     5: dict(segs=[[245.9, 265.23], [265.23, 279.66], [279.66, 287.14]], q=257.830, v=265.230, end=296.063, t1="मकान मालिक ने", t2="डिपॉज़िट से पैसे काटे?"),
     6: dict(segs=[[302.3, 319.01], [319.01, 334.94], [339.64, 345.98]], q=311.610, v=319.010, end=345.976, t1="ख़राब सामान पर", t2="'नो एक्सचेंज'?")}
SUF = "_full" if "--full" in sys.argv else ""
CROPS = {1: [[38.0, 900], [40.4, 1150], [45.77, 450]], 2: [[96.0, 1500], [100.8, 520]], 3: [[142.6, 520], [148.9, 620]],
         4: [[194.8, 1380]], 5: [[245.9, 640], [250.7, 1270]], 6: [[302.3, 520]]}
COUNT = {1: [56.136, 58.512], 2: [113.023, 115.403], 3: [158.349, 160.729], 4: [209.069, 211.449], 5: [262.850, 265.230], 6: [316.630, 319.010]}
for k in C:
    C[k]["count"] = COUNT[k]
    if SUF: C[k]["crops"] = CROPS[k]
for n in [int(x) for x in sys.argv[1:] if x.isdigit()] or C:
    c = dict(C[n], n=n, out=f"/home/claude/sg/pk/sh{n}{SUF}/sahi-galat-short{n}{SUF}.mp4"); make(c)
