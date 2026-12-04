from pathlib import Path


with open(Path(__file__).parent / "input.txt") as f:
    barcodes = [line.strip() for line in f if line.strip()]

total = 0
for barcode in barcodes:
    for k in range(1, len(barcode) + 1):
        slots = [None] * k
        ok = True
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            if slots[i % k] is None:
                slots[i % k] = c
            elif slots[i % k] != c:
                ok = False
                break
        if ok:
            total += k
            break

print(total)
