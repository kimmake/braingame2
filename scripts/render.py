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
        caps.append(f"drawtext=fontfile={FONT}:text='{c['text']}':fontsize={fs}:fontcolor=white:x=(w-text_w)/2:y={cy}:"
                    f"box=1:boxcolor=black@{ba}:boxborderw=16:shadowcolor=black@0.4:shadowx=1:shadowy=1:enable='between(t,{s0:.2f},{s1:.2f})'")
        f=lambda x:"%02d:%02d:%02d,%03d"%(int(x//3600),int(x//60%60),int(x%60),int(x%1*1000))
        srt.append(f"{i+1}\n{f(s0)} --> {f(s1)}\n{c['text']}\n")
    open(T["output"].replace(".mp4",".srt"),"w").write("\n".join(srt))
dt = (f"drawtext=fontfile={FONT}:text='{t['text']}':fontsize=44:fontcolor=white:x=(w-text_w)/2:y=170:"
      f"shadowcolor=black@0.35:shadowx=1:shadowy=1:enable='between(t,{t['start']},{t['end']})'")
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
