from collections import defaultdict
from sentence_transformers import SentenceTransformer
from guards import safe_to_reuse

model = SentenceTransformer("all-MiniLM-L6-v2")

# 1. Read the file. Each header sets the label and group for the lines below it.
pairs = []
header = None
for line in open("pairs.txt", encoding="utf-8"):
    line = line.strip()
    if not line:
        continue
    if line.startswith("#"):
        header = line.lstrip("# ").strip()
        continue
    a, b = [s.strip() for s in line.split("|")[-2:]]  # last two parts = the two questions
    label = "hit" if "should hit" in header else "miss"
    pairs.append({"label": label, "group": header, "a": a, "b": b})



# 2. Score every pair: embed all questions in two batches, then dot product per row.
A = model.encode([p["a"] for p in pairs], normalize_embeddings=True)
B = model.encode([p["b"] for p in pairs], normalize_embeddings=True)
for p, s in zip(pairs, (A * B).sum(axis=1)):
    p["score"] = float(s)
    p['ok']=safe_to_reuse(p["a"],p["b"])

n_hit = sum(1 for p in pairs if p["label"] == "hit")
n_miss = sum(1 for p in pairs if p["label"] == "miss")
print(f"pairs that should hit: {n_hit} | pairs that must miss: {n_miss}\n")



# 3. Try many thresholds and count what a cache would do at each one.
print("threshold | hit rate | false-hit rate | precision")
for i in range(50, 100, 5):
    t = i / 100
    true_hits = sum(1 for p in pairs if p["label"] == "hit" and (p["score"] >= t and p['ok']))
    false_hits = sum(1 for p in pairs if p["label"] == "miss" and (p["score"] >= t and p['ok']))
    served = true_hits + false_hits
    precision = f"{true_hits / served:5.0%}" if served else "  n/a"
    print(f"  {t:.2f}    | {true_hits / n_hit:6.0%}   | {false_hits / n_miss:8.0%}       | {precision}")

# 4. At one chosen threshold, show which groups of pairs would hit.
T = 0.73
print(f"\nPer group at threshold {T}: how many pairs would be served from cache")
groups = defaultdict(list)
for p in pairs:
    groups[(p["label"], p["group"])].append(p)
for (label, group), items in groups.items():
    n = sum(1 for p in items if p["score"] >= T and p['ok'])
    print(f"{label:4} | {group[:45]:45} | {n}/{len(items)}")