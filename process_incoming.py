"""Ask a question from the terminal."""
import joblib

from rag_utils import answer, mmss

df = joblib.load("embeddings.joblib")
question = input("Ask a Question: ").strip()
if not question:
    raise SystemExit("Please type a question.")

text, best = answer(df, question)
print("\n" + text)
print("\nBest matching lecture parts:")
for r in best.head(3).itertuples():
    print(f"Lecture {r.number}: {r.title} | {mmss(r.start)}-{mmss(r.end)}")
