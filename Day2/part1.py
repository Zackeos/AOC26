from pathlib import Path


route="roygbv"

#distance o, g = 2, distance r, r = 6, distance r, g = 3

def distance(a, b, route):
    a_index = route.index(a)
    b_index = route.index(b)
    return (b_index - a_index) % len(route) or len(route)
print(distance("r", "r", route))

example = "obbvb"



with open(Path(__file__).parent / "input.txt") as f:
    instructions=f.read().strip()

instructions =  "r" + instructions
# instructions = "r" + example

total = 0
for x in range(len(instructions)-1):
    step = distance(instructions[x], instructions[x+1], route)
    total += step

print(total)
        