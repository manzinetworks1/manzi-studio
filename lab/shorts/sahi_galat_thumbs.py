from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FD = "/home/claude/manzi-studio/render/fonts/"
def F(s, w="Bold"): return ImageFont.truetype(FD + f"Poppins-{w}.ttf", s, layout_engine=ImageFont.Layout.RAQM)
Y, RED, GRN, W = "#FFD54A", "#E53935", "#2E9E4F", "white"
def pop(im, k=1.12):  # a little extra colour and contrast so it reads on a phone
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(k)).enhance(1.06)
def text(d, xy, s, size, col=W, anchor="la", stroke=8, w="Bold"):
    d.text(xy, s, font=F(size, w), fill=col, stroke_width=stroke, stroke_fill="black", anchor=anchor)
def tw(d, s, size, w="Bold"): b = d.textbbox((0, 0), s, font=F(size, w)); return b[2] - b[0]
def pill(d, x, y, s, size, bg, anchor="l"):
    w = tw(d, s, size); h = int(size * 1.5)
    if anchor == "c": x -= (w + size) // 2
    d.rounded_rectangle([x, y, x + w + size, y + h], radius=h // 3, fill=bg, outline="black", width=4)
    d.text((x + size // 2, y + h // 2), s, font=F(size), fill=W, anchor="lm")
    return x + w + size
def shade(im, side, a=0.85, frac=0.55):
    Wd, Ht = im.size; g = Image.new("L", im.size); d = ImageDraw.Draw(g)
    n = int((Wd if side in ("left", "right") else Ht) * frac)
    for i in range(n):
        v = int(255 * a * (1 - i / n) ** 1.4)
        if side == "left": d.line([(i, 0), (i, Ht)], fill=v)
        elif side == "right": d.line([(Wd - 1 - i, 0), (Wd - 1 - i, Ht)], fill=v)
        elif side == "bottom": d.line([(0, Ht - 1 - i), (Wd, Ht - 1 - i)], fill=v)
        else: d.line([(0, i), (Wd, i)], fill=v)
    return Image.composite(Image.new("RGB", im.size, "black"), im, g)
def frame(t):
    im = pop(Image.open(f"c{t}.jpg").convert("RGB"))
    if t == 43:   # soften the background behind the waiter (hides the blurred board) like a shallow-focus lens
        m = Image.new("L", im.size); ImageDraw.Draw(m).rectangle([1450, 0, 1920, 640], fill=255)
        im = Image.composite(im.filter(ImageFilter.GaussianBlur(28)), im, m.filter(ImageFilter.GaussianBlur(40)))
    return im
def crop(im, cx, cy, w, h):
    x0 = max(0, min(im.width - w, cx - w // 2)); y0 = max(0, min(im.height - h, cy - h // 2))
    return im.crop((x0, y0, x0 + w, y0 + h))

# ---------- long video: 1280x720
# A: Rahul puzzled + "6 में से कितने सही?"
a = crop(frame(9), 1150, 470, 1440, 810).resize((1280, 720), Image.LANCZOS); a = shade(a, "right", .9, .5); d = ImageDraw.Draw(a)
text(d, (1245, 150), "6 में से", 92, W, "ra"); text(d, (1245, 265), "कितने सही?", 112, Y, "ra")
x = 760
x = pill(d, x, 470, "सही ✓".replace(" ✓", ""), 46, GRN) + 18; pill(d, x, 470, "गलत", 46, RED)
text(d, (1245, 640), "कानूनन सही या गलत? · भाग 1", 34, W, "ra", 5, "Medium"); a.save("long_A.png")
# B: waiter close-up + service charge question
b = crop(frame(43), 1250, 540, 1920, 1080).resize((1280, 720), Image.LANCZOS); b = shade(b, "left", .9, .55); d = ImageDraw.Draw(b)
text(d, (45, 120), "सर्विस चार्ज", 100, W); text(d, (45, 240), "देना ज़रूरी?", 110, Y)
pill(d, 50, 420, "सही या गलत?", 52, RED); text(d, (50, 640), "कानूनन सही या गलत? · भाग 1", 32, W, "la", 5, "Medium"); b.save("long_B.png")
# C: split — shop vs restaurant, the twist
c = Image.new("RGB", (1280, 720))
l = crop(frame(106), 760, 560, 1080, 1215).resize((640, 720), Image.LANCZOS)
r = crop(frame(147), 900, 560, 1080, 1215).resize((640, 720), Image.LANCZOS)
c.paste(l, (0, 0)); c.paste(r, (640, 0)); c = shade(c, "top", .85, .45); c = shade(c, "bottom", .8, .4); d = ImageDraw.Draw(c)
d.rectangle([634, 0, 646, 720], fill="black"); d.polygon([(600, 330), (680, 330), (640, 400)], fill=Y)
text(d, (640, 30), "MRP से ज़्यादा दाम", 78, W, "ma")
pill(d, 320, 560, "दुकान पर?", 50, RED, "c"); pill(d, 960, 560, "टेबल पर?", 50, GRN, "c")
text(d, (640, 135), "एक सही, एक गलत", 58, Y, "ma"); c.save("long_C.png")

# ---------- Short covers: 1080x1920
SH = [(43, 1300, "सर्विस चार्ज", "देना ज़रूरी?"), (100, 1450, "ठंडी के लिए", "₹5 ज़्यादा?"),
      (147, 700, "रेस्टोरेंट में", "MRP से ज़्यादा?"), (203, 1380, "सैलरी", "45 दिन बाद?"),
      (252, 660, "डिपॉज़िट से", "पैसे काटे?"), (305, 1480, "ख़राब सामान,", "नो एक्सचेंज?")]
for n, (t, cx, l1, l2) in enumerate(SH, 1):
    im = crop(frame(t), cx, 540, 608, 1080).resize((1080, 1920), Image.LANCZOS)
    im = shade(im, "bottom", .92, .5); im = shade(im, "top", .7, .22); d = ImageDraw.Draw(im)
    pill(d, 540, 90, f"स्थिति {n} / 6", 44, "#1F2A44", "c")
    text(d, (540, 1250), l1, 104, W, "ma"); text(d, (540, 1390), l2, 120, Y, "ma")
    x = 540 - (tw(d, "सही", 70) + tw(d, "गलत", 70) + 2 * 70 + 40) // 2
    x = pill(d, x, 1620, "सही", 70, GRN) + 40; pill(d, x, 1620, "गलत", 70, RED)
    text(d, (540, 1810), "कानूनन सही या गलत?", 40, W, "ma", 5, "Medium")
    im.save(f"short{n}_cover.png")

L = Image.new("RGB", (1280, 2160)); [L.paste(Image.open(f"long_{k}.png"), (0, i * 720)) for i, k in enumerate("ABC")]; L.resize((640, 1080)).save("long_all.jpg")
S = Image.new("RGB", (6 * 360, 640)); [S.paste(Image.open(f"short{i}_cover.png").resize((360, 640)), ((i - 1) * 360, 0)) for i in range(1, 7)]; S.save("short_all.jpg")
