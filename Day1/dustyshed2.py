from collections import Counter
from math import prod
from pathlib import Path

path = Path("Day1") / "input.txt"
with path.open() as f:
    counts = Counter(int(line) for line in f if line.strip())
#end with
most_common = [n for n, _ in counts.most_common(3)]
least_common = [n for n, _ in counts.most_common()[:-4:-1]]
print("Most Common:", prod(most_common))
print("Least Common:", prod(least_common))