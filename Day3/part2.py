from pathlib import Path



with open(Path(__file__).parent / "input.txt") as f:
    grid = [line.strip() for line in f]

total = 0
#same as part 1, but search all directions right and down for a second #
#use the route from first hash to second hash rotated 90 deg to find other 2 corners

def is_hash(x, y):
    return 0 <= y < len(grid) and 0 <= x < len(grid[y]) and grid[y][x] == "#"

for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "#":
            for y2 in range(y, len(grid)):
                for x2 in range(x+1, len(grid[y2])):
                    if grid[y2][x2] == "#":
                        dx = x2 - x
                        dy = y2 - y
                        if is_hash(x2 - dy, y2 + dx) and is_hash(x - dy, y + dx):
                            total += 1


print(total)
