#!/usr/bin/env python3
"""Generate deterministic synthetic assets for CI render testing."""
from pathlib import Path
import json, wave, math, struct
from PIL import Image, ImageDraw

root=Path("story_video/testdata")
(root/"assets").mkdir(parents=True,exist_ok=True)
for n, text in enumerate(["AI PINTAR TEST SCENE 1","AI PINTAR TEST SCENE 2"],1):
    im=Image.new("RGB",(360,640),(20*n,40,90))
    d=ImageDraw.Draw(im)
    d.text((30,270),text,fill="white")
    im.save(root/f"assets/scene_{n:02}.jpg")
# 4 seconds of a low-volume sine wave; not intended as content, just mux test audio.
rate=16000; seconds=4
with wave.open(str(root/"assets/test.wav"),"wb") as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate)
    frames=[]
    for i in range(rate*seconds):
        val=int(900*math.sin(2*math.pi*440*i/rate))
        frames.append(struct.pack("<h",val))
    w.writeframes(b"".join(frames))
manifest={
 "title":"Render Integration Test",
 "scenes":[
  {"id":1,"duration":2,"image":"assets/scene_01.jpg","caption":"Scene 1"},
  {"id":2,"duration":2,"image":"assets/scene_02.jpg","caption":"Scene 2"}
 ],
 "audio":"assets/test.wav"
}
(root/"manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
print("Synthetic assets created")
