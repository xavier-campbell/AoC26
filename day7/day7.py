from z3 import Real, Solver, sat

with open("input.txt") as f:
    input = f.read().strip()

coordinates = {}
unassigned = []

for i, line in enumerate(input.splitlines()):
    # print(f"{i}: {line}")
    words = []
    for word in line.split(" "):
        words.append(word)
    if words[2] == "at":
        x, y = words[3].split(",")
        coordinates.update({words[0]: (int(x), int(y))})
    else:
        unassigned.append(words)

# print(coordinates)
# print(unassigned)

while unassigned:
    for clue in unassigned:
        if clue[3] == "from":
            anchor = clue[4]
            offset_x, offset_y = clue[2].split(",")
            if anchor in coordinates:
                start_x, start_y = coordinates[anchor]
                coordinates.update(
                    {clue[0]: (start_x + int(offset_x), start_y + int(offset_y))}
                )
            elif clue[0] in coordinates:
                start_x, start_y = coordinates[clue[0]]
                coordinates.update(
                    {anchor: (start_x - int(offset_x), start_y - int(offset_y))}
                )
            else:
                continue
        if clue[2] == "between":
            anchor1 = clue[3]
            anchor2 = clue[5]
            midpoint = clue[0]
            if anchor1 in coordinates and anchor2 in coordinates:
                x1, y1 = coordinates[anchor1]
                x2, y2 = coordinates[anchor2]
                coordinates.update({clue[0]: ((x1 + x2) // 2, (y1 + y2) // 2)})
            elif midpoint in coordinates and (
                anchor1 in coordinates or anchor2 in coordinates
            ):
                known, unknown = (
                    (anchor1, anchor2) if anchor1 in coordinates else (anchor2, anchor1)
                )
                mid_x, mid_y = coordinates[midpoint]
                known_x, known_y = coordinates[known]
                coordinates.update(
                    {unknown: (2 * mid_x - known_x, 2 * mid_y - known_y)}
                )
            else:
                continue
        unassigned.remove(clue)

    if "SHOVEL" in coordinates:
        break

print(coordinates["SHOVEL"])

# Part 2

xs, ys = {}, {}


def point(name):
    if name not in xs:
        xs[name] = Real(f"{name}_x")
        ys[name] = Real(f"{name}_y")
    return xs[name], ys[name]


s = Solver()

for line in input.splitlines():
    w = line.split()
    x, y = point(w[0])

    if w[2] == "at":
        cx, cy = map(int, w[3].split(","))
        s.add(x == cx, y == cy)
    elif w[2] == "between":
        ax, ay = point(w[3])
        bx, by = point(w[5])
        s.add(2 * x == ax + bx, 2 * y == ay + by)
    else:
        dx, dy = map(int, w[2].split(","))
        ax, ay = point(w[4])
        s.add(x == ax + dx, y == ay + dy)

if s.check() == sat:
    m = s.model()
    for name in ("SHOVEL", "X"):
        px, py = point(name)
        print(f"{name}: {m[px]},{m[py]}")
else:
    print("no solution")
