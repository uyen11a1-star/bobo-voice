import os, subprocess
from vieneu import Vieneu

voices = [v.strip() for v in os.environ["VOICES"].split(",") if v.strip()]
lines = [l.strip() for l in open("script.txt", encoding="utf-8") if l.strip()]
tts = Vieneu()
print("VOICES:", tts.list_preset_voices())
os.makedirs("out", exist_ok=True)
names = open("out/voices.txt", "w", encoding="utf-8")

for n, voice in enumerate(voices, 1):
    d = f"out/voice{n}"
    os.makedirs(d, exist_ok=True)
    names.write(f"voice{n} = {voice}\n")
    try:
        files = []
        for i, line in enumerate(lines, 1):
            audio = tts.infer(text=line, voice=voice)
            p = f"{d}/{i:03d}.wav"
            tts.save(audio, p)
            files.append(p)
        with open(f"{d}/list.txt", "w") as f:
            for p in files:
                f.write(f"file '{os.path.abspath(p)}'\n")
        subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
                        f"{d}/list.txt", "-c", "copy", f"{d}/story.wav"], check=True)
    except Exception as e:
        print(f"LOI giong {voice}: {e}")
names.close()
