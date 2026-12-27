"""Transcribe MP3 lectures (Hindi audio -> English text) with timestamps."""
import json
import os

import whisper

os.makedirs("jsons", exist_ok=True)
model = whisper.load_model("large-v2")

for audio in sorted(os.listdir("audios")):
    if not audio.endswith(".mp3") or "_" not in audio:
        continue
    output = f"jsons/{audio}.json"
    if os.path.exists(output):
        print(f"Already transcribed: {audio}")
        continue
    number, title = audio[:-len(".mp3")].split("_", 1)
    print(number, title)
    result = model.transcribe(audio=f"audios/{audio}", language="hi",
                              task="translate", word_timestamps=False)
    chunks = [{"number": number, "title": title, "start": s["start"],
               "end": s["end"], "text": s["text"]} for s in result["segments"]]
    with open(output, "w", encoding="utf-8") as f:
        json.dump({"chunks": chunks, "text": result["text"]}, f)
