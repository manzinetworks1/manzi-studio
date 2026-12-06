from PIL import Image, ImageDraw, ImageFont
FD="/home/claude/manzi-studio/render/fonts/"
def F(s,w="Bold"): return ImageFont.truetype(FD+f"Poppins-{w}.ttf", s, layout_engine=ImageFont.Layout.RAQM)
def grad(im, side, strength=0.85, frac=0.6):
    W,H=im.size; g=Image.new("L",(W,H)); d=ImageDraw.Draw(g)
    for i in range(int(W*frac)):
        a=int(255*strength*(1-i/(W*frac))**1.3)
        x = i if side=="left" else W-1-i
        d.line([(x,0),(x,H)],fill=a)
    if side=="top":
        g=Image.new("L",(W,H)); d=ImageDraw.Draw(g)
        for j in range(int(H*frac)):
            d.line([(0,j),(W,j)],fill=int(255*strength*(1-j/(H*frac))**1.2))
    return Image.composite(Image.new("RGB",(W,H),"black"),im,g)
def lines(im, items, x, y, anchor="l"):
    d=ImageDraw.Draw(im)
    for txt,size,col in items:
        f=F(size); x0,y1,x1,y2=d.textbbox((0,0),txt,font=f,stroke_width=7)
        xx = x - x0 if anchor=="l" else x-(x1-x0)-x0
        d.text((xx,y-y1),txt,font=f,fill=col,stroke_width=7,stroke_fill="black"); y+=(y2-y1)-8
    return im
def pill(im, txt, x, y):
    d=ImageDraw.Draw(im); f=F(30,"Bold"); w=d.textlength(txt,font=f)
    d.rounded_rectangle([x,y,x+w+36,y+52],radius=12,fill="#C62828"); d.text((x+18,y+4),txt,font=f,fill="white")
    return im
Y="#FFD54A"
a=grad(Image.open("f19.5.png").convert("RGB"),"right",0.9,0.55)
a=lines(a,[("13 साल बाद",104,"white"),("इजाज़त",140,Y)],1250,190,"r"); a=pill(a,"SUPREME COURT · 2026",800,560); a.save("thumb_A.png")
b=grad(Image.open("f181.png").convert("RGB"),"left",0.92,0.6)
b=lines(b,[("पहली बार",130,Y),("इच्छा मृत्यु की",92,"white"),("इजाज़त",120,"white")],50,120); b=pill(b,"HARISH RANA CASE",55,590); b.save("thumb_B.png")
c=grad(Image.open("f229.png").convert("RGB"),"top",0.9,0.55)
c=lines(c,[("सम्मान से जाने",104,"white"),("का हक़?",130,Y)],40,40); c=pill(c,"पहला PASSIVE EUTHANASIA केस",45,330); c.save("thumb_C.png")
s=Image.new("RGB",(1280,2160)); [s.paste(Image.open(f"thumb_{k}.png"),(0,i*720)) for i,k in enumerate("ABC")]; s.resize((640,1080)).save("all.jpg")
