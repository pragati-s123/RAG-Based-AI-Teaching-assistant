"""Measure retrieval quality on hand-labelled questions."""
import joblib

from rag_utils import retrieve

# (question, lecture number, start second, end second)
TESTS = [
    ("What are the attributes of the video tag?", "10", 156, 284),
    ("What does the preload attribute do?", "10", 455, 499),
    ("How can I embed another website in my page?", "10", 689, 741),
    ("Why is my SVG file not showing in the browser?", "10", 633, 671),
    ("Why is my audio tag not visible?", "10", 323, 340),
    ("What is cumulative layout shift?", "6", 128, 172),
    ("What is a good LCP score?", "6", 172, 198),
    ("What is First Input Delay?", "6", 198, 222),
    ("How do I generate a Lighthouse report?", "6", 234, 279),
    ("Are meta keywords still useful?", "6", 635, 671),
    ("How do I link a CSS file to HTML?", "2", 887, 930),
    ("How do I add JavaScript to my page?", "2", 985, 1040),
    ("What is the difference between git and GitHub?", "2", 208, 223),
    ("How can I earn money with web development?", "2", 1392, 1661),
]
OFF_TOPIC = ["How do I cook biryani?", "Who won the last cricket world cup?"]

df = joblib.load("embeddings.joblib")
hits = precision = recall = mrr = 0

for question, lecture, start, end in TESTS:
    rows = list(retrieve(df, question).itertuples())
    good = [str(r.number) == lecture and r.start < end and r.end > start for r in rows]
    covered = len({s for r in rows if str(r.number) == lecture
           for s in range(start, end) if r.start <= s < r.end})
    hits += any(good)
    precision += sum(good) / len(rows)
    recall += covered / (end - start)
    mrr += 1 / (good.index(True) + 1) if any(good) else 0
    print(f"{sum(good)}/5 relevant | top score {rows[0].score:.2f} | {question}")

n = len(TESTS)
print(f"\nHit@5: {hits / n:.2f}  Precision@5: {precision / n:.2f}  "
      f"Time-recall@5: {recall / n:.2f}  MRR: {mrr / n:.2f}")

print("\nOff-topic top scores (compare with the scores above):")
for question in OFF_TOPIC:
    print(f"{retrieve(df, question).score.iloc[0]:.2f} | {question}")
