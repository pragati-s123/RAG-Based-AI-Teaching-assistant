"""Create embeddings for all chunks and save them."""
import json
import os

import joblib
import pandas as pd

from rag_utils import create_embedding

BATCH = 32
records = []

for name in sorted(os.listdir("newjsons")):
    if not name.endswith(".json"):
        continue
    with open(os.path.join("newjsons", name), encoding="utf-8") as f:
        chunks = json.load(f)["chunks"]
    print(f"Creating embeddings for {name}")
    for i in range(0, len(chunks), BATCH):
        batch = chunks[i:i + BATCH]
        for chunk, vector in zip(batch, create_embedding([c["text"] for c in batch])):
            records.append({**chunk, "chunk_id": len(records), "embedding": vector})

if not records:
    raise SystemExit("No chunks found. Run merge_chunks.py first.")

joblib.dump(pd.DataFrame(records), "embeddings.joblib")
print(f"Saved {len(records)} chunks")
