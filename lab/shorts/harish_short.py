import subprocess, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC = "/home/claude/hr/f2/harish-rana-v-union-of-india-2026.mp4"
SRT = "/home/claude/hr/f2/harish-rana-v-union-of-india-2026.hi.srt"
FD = "/home/claude/manzi-studio/render/fonts/"
ARROW = "/home/claude/manzi-studio/lab/shorts/arrow.png"
SEGS = [(0.0, 25.66), (173.28, 184.28), (217.56, 225.56)]
FG_Y, FG_H = 560, 608
def font(w, s): return ImageFont.truetype(FD + f"Poppins-{w}.ttf", s, layout_engine=ImageFont.Layout.RAQM)

# ---- captions from the long video's SRT, re-timed into the Short, split into short chunks
def secs(x): h, m, s = x.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
cues = []
for blk in open(SRT, encoding="utf-8").read().strip().split("\n\n"):
    l = blk.split("\n"); a, b = [secs(x.strip()) for x in l[1].split("-->")]; cues.append((a, b, " ".join(l[2:])))
ev, off = [], 0.0
for sa, sb in SEGS:
    for a, b, txt in cues:
        if b <= sa + 0.05 or a >= sb - 0.05: continue
        a, b = max(a, sa), min(b, sb)
        w = txt.split(); n = max(1, round(len(w) / 4)); size = -(-len(w) // n)
        chunks = [" ".join(w[i:i + size]) for i in range(0, len(w), size)]
        tot = sum(len(c) for c in chunks); t = a
        for c in chunks:
            d = (b - a) * len(c) / tot; ev.append((t - sa + off, t + d - sa + off, c)); t += d
    off += sb - sa
BODY = off

def text_png(path, lines, y0, f, fill="white", stroke=5, gap=16, W=1080, H=1920):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); y = y0
    for ln in lines:
        x0, y1, x1, y2 = d.textbbox((0, 0), ln, font=f, stroke_width=stroke)
        d.text(((W - (x1 - x0)) / 2 - x0, y - y1), ln, font=f, fill=fill, stroke_width=stroke, stroke_fill="black")
        y += (y2 - y1) + gap
    im.save(path)

def wrap(txt, f, maxw=940):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1))); out, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur: out.append(cur); cur = w
        else: cur = t
    return out + [cur]

capf = font("Medium", 44)
for i, (a, b, c) in enumerate(ev):
    text_png(f"cap{i:02d}.png", wrap(c, capf), FG_Y + FG_H + 70, capf, stroke=4)
# title bar
im = Image.new("RGBA", (1080, 1920)); d = ImageDraw.Draw(im)
tf = font("Bold", 66)
for k, (ln, col) in enumerate([("भारत का पहला", "white"), ("Passive Euthanasia फ़ैसला", "#FFD54A")]):
    x0, y1, x1, y2 = d.textbbox((0, 0), ln, font=tf, stroke_width=6)
    d.text(((1080 - (x1 - x0)) / 2 - x0, 250 + k * 100 - y1), ln, font=tf, fill=col, stroke_width=6, stroke_fill="black")
im.save("title.png")

# ---- body: blurred full-frame background + the 16:9 picture + title + captions
ins, fc = [], []
for k, (a, b) in enumerate(SEGS):
    ins += ["-ss", str(a), "-t", str(b - a), "-i", SRC]
    fc.append(f"[{k}:v]setpts=PTS-STARTPTS,fps=30[v{k}];[{k}:a]asetpts=PTS-STARTPTS,aresample=48000[a{k}]")
n = len(SEGS)
fc.append("".join(f"[v{k}][a{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca0]")
fc.append(f"[cv]split[x][y];[x]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.18[bg];[y]scale=1080:{FG_H}[fg];[bg][fg]overlay=0:{FG_Y}[s0]")
ins += ["-i", "title.png"]; fc.append(f"[s0][{n}:v]overlay=0:0[s1]")
last = "s1"
for i, (a, b, c) in enumerate(ev):
    ins += ["-i", f"cap{i:02d}.png"]; j = n + 1 + i
    fc.append(f"[{last}][{j}:v]overlay=0:0:enable='between(t,{a:.2f},{b - 0.02:.2f})'[c{i}]"); last = f"c{i}"
# short audio fades at the joins so the cuts don't click
fc.append(f"[ca0]afade=t=out:st={BODY - 0.4:.2f}:d=0.4[ca]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "[ca]",
                "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-c:a", "aac", "-ar", "48000", "-ac", "2", "body.mp4"], check=True)

# ---- ending: blurred last picture, Hindi call to action, arrow bouncing down at the related-video chip
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "225.3", "-i", SRC, "-frames:v", "1", "-vf", "scale=-2:1920,crop=1080:1920", "endsrc.png"], check=True)
bgim = Image.open("endsrc.png").convert("RGB").filter(ImageFilter.GaussianBlur(28))
bgim = Image.eval(bgim, lambda v: int(v * 0.45))
d = ImageDraw.Draw(bgim)
for ln, f, y, col in [("पूरा केस देखें", font("Bold", 92), 900, "white"),
                      ("नीचे दिए वीडियो पर टैप करें", font("Medium", 50), 1040, "#FFD54A")]:
    x0, y1, x1, y2 = d.textbbox((0, 0), ln, font=f, stroke_width=5)
    d.text(((1080 - (x1 - x0)) / 2 - x0, y - y1), ln, font=f, fill=col, stroke_width=5, stroke_fill="black")
bgim.save("end_bg.png")
END = 3.5
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(END), "-i", "end_bg.png", "-loop", "1", "-t", str(END), "-i", ARROW,
                "-f", "lavfi", "-t", str(END), "-i", "anullsrc=r=48000:cl=stereo",
                "-filter_complex", "[0:v]fps=30,format=yuv420p[b];[b][1:v]overlay=x=300:y='1300+40*abs(sin(2*PI*1.6*t))'[v]",
                "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-c:a", "aac", "-ar", "48000", "-ac", "2", "end.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "body.mp4", "-i", "end.mp4", "-filter_complex", "[0:v]setsar=1[p];[1:v]setsar=1[q];[p][0:a][q][1:a]concat=n=2:v=1:a=1[v][a]",
                "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", "harish_rana_short.mp4"], check=True)
print("body", round(BODY, 2), "captions", len(ev))
