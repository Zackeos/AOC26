from pathlib import Path


route="roygbv"

#distance o, g = 2, distance r, r = 6, distance r, g = 3

def distance(a, b, route):
    a_index = route.index(a)
    b_index = route.index(b)
    return (b_index - a_index) % len(route) or len(route)

distancedict = {}
for a in route:
    for b in route:
        distancedict[(a,b)] = distance(a, b, route)


def distances(a):
    return sorted([(b, distancedict[(a,b)]) for b in route], key=lambda x: x[1], reverse=True)



example="rybryb"


with open(Path(__file__).parent / "input.txt") as f:
    instructions=f.read().strip()

# instructions = example

best_program=""
total=0
pos="r"
while True:
    if not instructions:
        break
    distances_from_pos = distances(pos)
    for d in distances_from_pos:
        if d[0] in instructions:
            pos = d[0]
            best_program += d[0]
            total += d[1]
            instructions = instructions.replace(d[0], "", 1)
            break



print(best_program)
print(total)