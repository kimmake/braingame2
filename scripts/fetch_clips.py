#!/usr/bin/env python3
"""clips_urls.json ({source_key: url}) 의 영상을 assets/clips/<key>.mp4 로 받는다."""
import json, os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
os.makedirs("assets/clips", exist_ok=True)
for k, u in json.load(open("clips_urls.json")).items():
    subprocess.run(["curl","-sS","-m","120","-o",f"assets/clips/{k}.mp4",u], check=True)
