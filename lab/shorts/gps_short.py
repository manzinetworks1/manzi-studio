import subprocess
F="/home/claude/gps/mummy_vs_gps_v3.mp4"; FONTS="/home/claude/manzi-studio/render/fonts"
segs=[(28.7,37.9),(45.0,51.9),(62.8,74.8),(75.0,83.95),(92.4,102.5)]
lines=[(28.95,"Don't go this way, there are potholes here!"),(33.51,"GPS: Madam, I didn't make the potholes."),
 (45.24,"I've lived in this city for 25 years!"),(48.95,"Mummy, this is going viral."),
 (63.15,"GPS: Sir, yesterday you stopped for samosas."),(65.6,"The doctor said no, right?"),(71.99,"Papa, you're finished."),
 (75.14,"GPS: I'm tired. I have some self-respect too."),(80.2,"Papa, the GPS is crying!"),
 (95.16,"This isn't Mehra ji's wedding."),(98.87,"The food looks good. Sit down.")]
def ts(s): return f"0:{int(s//60):02d}:{s%60:05.2f}"
ev=[]; off=0.0; parts=[]
for k,(a,b) in enumerate(segs):
    for t0,txt in lines:
        if a<=t0<b:
            w=txt.upper().split(); chunks=[" ".join(w[i:i+3]) for i in range(0,len(w),3)]
            per=0.75; s=t0-a+off
            for c in chunks:
                ev.append((s,min(s+per,b-a+off),c)); s+=per
    off+=b-a
with open("subs_short.ass","w") as f:
    f.write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginV\nStyle: C,Poppins,52,&H00FFFFFF,&H00000000,&H80000000,1,1,4,0,8,0\n\n[Events]\nFormat: Layer, Start, End, Style, MarginL, MarginR, MarginV, Text\n")
    for s,e,c in ev: f.write(f"Dialogue: 0,{ts(s)},{ts(e)},C,0,0,1250,{c}\n")
ins=[];fc=[]
for k,(a,b) in enumerate(segs):
    ins+=["-ss",str(a),"-t",str(b-a),"-i",F]
    fc.append(f"[{k}:v]setpts=PTS-STARTPTS[v{k}];[{k}:a]asetpts=PTS-STARTPTS,aresample=48000[a{k}]")
n=len(segs)
fc.append("".join(f"[v{k}][a{k}]" for k in range(n))+f"concat=n={n}:v=1:a=1[cv][ca]")
fc.append("[cv]split[x][y];[x]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.15[bg];[y]crop=1500:990:210:0,scale=1080:713[fg];[bg][fg]overlay=0:470[v1]")
ins+=["-i","title_v.png"]
fc.append(f"[v1][{n}:v]overlay=0:0,subtitles=subs_short.ass:fontsdir={FONTS}[v]")
subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",";".join(fc),"-map","[v]","-map","[ca]","-c:v","libx264","-crf","18","-preset","veryfast","-c:a","aac","-ar","48000","-ac","2","body.mp4"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i","body.mp4","-i","part2.mp4","-filter_complex","[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]","-map","[v]","-map","[a]","-c:v","libx264","-crf","18","-preset","medium","-c:a","aac","-b:a","192k","-movflags","+faststart","mummy_vs_gps_short.mp4"],check=True)
