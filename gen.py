import os, subprocess
from vieneu import Vieneu

voice = os.environ["VOICE"]
os.makedirs("out", exist_ok=True)
lines = [l.strip() for l in open("script.txt", encoding="utf-8") if l.strip()]

tts = Vieneu()
print("VOICES:", tts.list_preset_voices())

files = []
for i, line in enumerate(lines, 1):
    audio = tts.infer(text=line, voice=voice)
    p = f"out/{i:03d}.wav"
    tts.save(audio, p)
    files.append(p)

with open("list.txt", "w") as f:
    for p in files:
        f.write(f"file '{p}'\n")
subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt",
                "-c", "copy", "out/story.wav"], check=True)
