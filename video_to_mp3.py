"""Convert lecture videos to MP3."""
import os
import subprocess

VIDEO_DIR = "rag_sample-videos"
AUDIO_DIR = "audios"

os.makedirs(AUDIO_DIR, exist_ok=True)

for file in sorted(os.listdir(VIDEO_DIR)):
    try:
        number = file.split(" [")[0].split(" #")[1]
    except IndexError:
        print(f"Skipped (no lecture number in name): {file}")
        continue
    title = file.split(" ｜ ")[0]
    output = os.path.join(AUDIO_DIR, f"{number}_{title}.mp3")
    if os.path.exists(output):
        print(f"Already converted: {output}")
        continue
    subprocess.run(["ffmpeg", "-i", os.path.join(VIDEO_DIR, file), output], check=True)
