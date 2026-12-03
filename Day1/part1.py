from collections import Counter
from math import prod
from pathlib import Path

counts = Counter()



with open(Path(__file__).parent / "input.txt") as f:
    for line in f:
        line = line.strip()
        counts[line] += 1

        
print(prod(int(id) for id, _ in sorted(counts.items(), key=lambda item: item[1])[:3]))





