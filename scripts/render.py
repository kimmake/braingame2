#!/usr/bin/env python3
"""timeline.json + assets/clips/*.mp4 -> output/grwm_36s.mp4 (FFmpeg).
Usage: python3 scripts/render.py   (FONT=/path/to/korean.ttf 로 자막 폰트 교체 가능)
BGM: assets/audio/bgm.mp3 가 있으면 -16dB로 믹스, 없으면 클립 현장음만."""
import json, os, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
T = json.load(open("timeline.json")); T["output"] = os.environ.get("OUT", T["output"]); W, H, FPS = T["width"], T["height"], T["fps"]
FONT = os.environ.get("FONT", "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc")
miss = [s["file"] for s in T["sources"].values() if not os.path.exists(s["file"])]
if miss: sys.exit("missing clips:\n  " + "\n  ".join(miss))
os.makedirs("output", exist_ok=True); os.makedirs("build", exist_ok=True)
def sh(*a): subprocess.run(a, check=True)
segs = []
for i, c in enumerate(T["cuts"]):
    src = T["sources"][c["src"]]["file"]; out = f"build/seg{i:02d}.mp4"
    vf = []
    if "crop" in c:  # x, y, w (fractions of frame), 9:16 kept
        x, y, w = c["crop"]; vf.append(f"crop=iw*{w}:ih*{w}:iw*{x}:ih*{y}")
    vf += [f"scale={W}:{H}:flags=lanczos", "setsar=1", f"fps={FPS}",
           "eq=saturation=0.97:contrast=1.02", "noise=alls=3:allf=t"]  # 폰 영상 질감 통일
    sh("ffmpeg","-y","-v","error","-ss",str(c["ss"]),"-t",str(c["d"]),"-i",src,
       "-vf",",".join(vf),"-af",f"aresample=44100,aformat=channel_layouts=stereo,apad,atrim=0:{c['d']},afade=t=in:d=0.02,afade=t=out:st={c['d']-0.03}:d=0.03",
       "-c:v","libx264","-crf","16","-preset","fast","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-r",str(FPS),out)
    segs.append(out)
open("build/list.txt","w").write("".join(f"file '{os.path.abspath(s)}'\n" for s in segs))
sh("ffmpeg","-y","-v","error","-f","concat","-safe","0","-i","build/list.txt","-c","copy","build/joined.mp4")
t = T["title"]
caps = []
if os.environ.get("CAPTIONS","1") != "0":
    starts=[0.0]
    for c in T["cuts"]: starts.append(starts[-1]+c["d"])
    st=T.get("captions_style",{}); fs=st.get("fontsize",46); cy=st.get("y",1330); ba=st.get("box_alpha",0.28)
    srt=[]
    for i,c in enumerate(T.get("captions",[])):
        a,b=c["cuts"]; s0,s1=starts[a]+0.1,starts[b+1]-0.1
        mode=os.environ.get("STYLE", st.get("mode","box"))
        en=f"enable='between(t,{s0:.2f},{s1:.2f})'"
        base=f"drawtext=fontfile={FONT}:text='{c['text']}':x=(w-text_w)/2:y={cy}:"
        if mode=="pop":   # 핀터레스트 1: 굵은 외곽선 + 컬러 포인트
            caps.append(base+f"fontsize={fs+16}:fontcolor=white:borderw=9:bordercolor=0xF06A9B:shadowcolor=black@0.35:shadowx=3:shadowy=4:{en}")
        elif mode=="line": # 핀터레스트 3: 얇은 하단 라인 + 반투명 박스
            caps.append(base+f"fontsize={fs}:fontcolor=white:box=1:boxcolor=white@0.22:boxborderw=14:{en}")
            caps.append(f"drawbox=x=(iw*0.2):y={cy+fs+30}:w=iw*0.6:h=2:color=white@0.9:t=fill:{en}")
        else:
            caps.append(base+f"fontsize={fs}:fontcolor=white:box=1:boxcolor=black@{ba}:boxborderw=16:shadowcolor=black@0.4:shadowx=1:shadowy=1:{en}")
        f=lambda x:"%02d:%02d:%02d,%03d"%(int(x//3600),int(x//60%60),int(x%60),int(x%1*1000))
        srt.append(f"{i+1}\n{f(s0)} --> {f(s1)}\n{c['text']}\n")
    open(T["output"].replace(".mp4",".srt"),"w").write("\n".join(srt))
t0,t1=t['start'],t['end']; en0=f"enable='between(t,{t0},{t1})'"
# 오프닝: 큰 글씨 + 0.25초 팝인 + 반투명 박스 + 하단 라인 (레퍼런스 3 톤, 임팩트 강화)
fs0=f"'if(lt(t-{t0},0.25),60+(t-{t0})*140,96)'"
dt = (f"drawtext=fontfile={FONT}:text='{t['text']}':fontsize={fs0}:fontcolor=white:x=(w-text_w)/2:y=300:"
      f"box=1:boxcolor=black@0.38:boxborderw=26:borderw=2:bordercolor=black@0.5:{en0},"
      f"drawbox=x=iw*0.14:y=300+96+54:w=iw*0.72:h=4:color=white@0.95:t=fill:{en0}")
if caps: dt = dt + "," + ",".join(caps)
cmd = ["ffmpeg","-y","-v","error","-i","build/joined.mp4"]
bgm = T.get("bgm")
if bgm and os.path.exists(bgm):
    cmd += ["-stream_loop","-1","-i",bgm,"-filter_complex",
      f"[0:v]{dt}[v];[1:a]volume=0.28,afade=t=in:d=0.5,afade=t=out:st=34.5:d=1.5[b];[0:a]volume=1.0[a0];[a0][b]amix=inputs=2:duration=first:normalize=0[a]",
      "-map","[v]","-map","[a]"]
else:
    print("BGM 없음: 현장음만 사용 (assets/audio/bgm.mp3 추가 시 자동 믹스)")
    cmd += ["-vf",dt]
cmd += ["-t",str(T["duration"]),"-c:v","libx264","-crf","21","-preset","medium","-pix_fmt","yuv420p","-r",str(FPS),
        "-c:a","aac","-b:a","192k","-movflags","+faststart",T["output"]]
sh(*cmd)
print(subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_name,width,height,r_frame_rate,duration","-of","compact",T["output"]],capture_output=True,text=True).stdout)
