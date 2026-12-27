"""Merge transcript segments into overlapping time-based chunks."""
import json
import os

CHUNK_SECONDS = 60
OVERLAP_SECONDS = 15
os.makedirs("newjsons", exist_ok=True)

for filename in sorted(os.listdir("jsons")):
    if not filename.endswith(".json"):
        continue
    with open(os.path.join("jsons", filename), encoding="utf-8") as f:
        data = json.load(f)

    number, title = filename.removesuffix(".json").removesuffix(".mp3").split("_", 1)
    number = str(int(number))  # "06" -> "6"
    segments = data["chunks"]
    merged = []
    i = 0
    while i < len(segments):
        # Add segments until the chunk would become longer than CHUNK_SECONDS.
        j = i + 1
        while j < len(segments) and segments[j]["end"] - segments[i]["start"] <= CHUNK_SECONDS:
            j += 1
        group = segments[i:j]
        merged.append({"number": number, "title": title,
                       "start": group[0]["start"], "end": group[-1]["end"],
                       "text": " ".join(s["text"].strip() for s in group)})
        if j == len(segments):
            break
        # Start the next chunk about OVERLAP_SECONDS before this one ended.
        next_i = i + 1
        while next_i < j and segments[next_i]["start"] < group[-1]["end"] - OVERLAP_SECONDS:
            next_i += 1
        i = next_i

    with open(os.path.join("newjsons", filename), "w", encoding="utf-8") as f:
        json.dump({"chunks": merged, "text": data["text"]}, f, indent=4)
    print(f"{filename}: {len(segments)} segments -> {len(merged)} chunks")