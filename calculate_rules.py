"""Recalculate directed pair association rules from the supplied CSV."""
import csv
from collections import defaultdict, Counter
from itertools import combinations
from pathlib import Path

root = Path(__file__).resolve().parent
baskets = defaultdict(set)
with (root / "grocery_transactions.csv").open(newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        baskets[row["Basket_ID"]].add(row["Item"])
n = len(baskets)
frequency = Counter(item for basket in baskets.values() for item in basket)
pairs = Counter(pair for basket in baskets.values() for pair in combinations(sorted(basket), 2))
rows = []
for (a, b), count in pairs.items():
    for x, y in [(a, b), (b, a)]:
        support = count / n
        confidence = count / frequency[x]
        lift = confidence / (frequency[y] / n)
        rows.append((x, y, count, support, confidence, lift))
rows.sort(key=lambda r: (r[5], r[3]), reverse=True)
with (root / "association_rules.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Antecedent", "Consequent", "Joint_Baskets", "Support", "Confidence", "Lift"])
    w.writerows(rows)
print(f"{n:,} baskets; {len(rows):,} directed rules")
