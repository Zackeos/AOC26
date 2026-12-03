from pathlib import Path



with open(Path(__file__).parent / "input.txt") as f:
    grid = [line.strip() for line in f]

total = 0
#check if a square is the top left corner of a grid aligned square
#go down the grid until another # is found, the assume that as bottom left corner
#check right of both the # by the distance between the two #s, if both are # then it is a square
#increase the count
#keep checking until the bottom of the grid is reached, counting all squares this is the top left of

for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "#":
            for y2 in range(y+1, len(grid)):
                if grid[y2][x] == "#":
                    distance = y2 - y
                    if x + distance < len(grid[y]):
                        if grid[y][x+distance] == "#" and grid[y2][x+distance] == "#":
                            total += 1


print(total)