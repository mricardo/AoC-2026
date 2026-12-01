from pathlib import Path
from collections import Counter

data = list(map(int, Path("Day1_Input.txt").read_text(encoding="utf-8").splitlines()))
counts = Counter(data)
ranked = counts.most_common()[-3:]

print(ranked[0][0] * ranked[1][0] * ranked[2][0])