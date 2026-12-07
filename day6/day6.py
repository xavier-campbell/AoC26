import math
from collections import defaultdict

with open("input.txt") as f:
    instructions = f.read().strip()

collection = defaultdict(list)

for line in instructions.split("\n"):
    node, connections = line.split("-")
    for c in connections.split(","):
        collection[node].append(c)
        collection[c].append(node)

side_length = int(math.sqrt(len(collection.keys())))
centre = (side_length // 2, side_length // 2)
placed = set()
graph_key_pos = {}
graph_key_id = {}

previous_node = None

def place(x, y, node):
    graph_key_pos[(x,y)] = node
    graph_key_id[node] = (x, y)
    placed.add(node)

first_corner = next(node for node, neighbours in collection.items() if len(neighbours) == 2)
place(0, 0, first_corner)
previous_node = first_corner

first_edge = next(node for node in collection[previous_node] if len(collection[node]) < 4 and node not in placed)
place(1, 0, first_edge)
previous_node = first_edge

for x in range(2, side_length):
    choice = next(node for node in collection[previous_node] if len(collection[node]) < 4 and node not in placed)
    place(x, 0, choice)
    previous_node = choice

for y in range(1, side_length):
    above = graph_key_pos[(0, y - 1)]
    node = next(node for node in collection[above] if len(collection[node]) < 4 and node not in placed)
    place(0, y, node)

    for x in range(1, side_length):
        left = graph_key_pos[(x - 1, y)]
        up = graph_key_pos[(x, y-1)]
        node = ((set(collection[left]) & set(collection[up])) - placed).pop()
        place(x, y, node)

print(graph_key_pos[centre])


# Part 2

# There are only 8 potential ways it can be oriented so just brute force all of them
transforms = [
    lambda x, y: ( x,  y),
    lambda x, y: (-y,  x),
    lambda x, y: (-x, -y),
    lambda x, y: ( y, -x),
    lambda x, y: (-x,  y),
    lambda x, y: ( x, -y),
    lambda x, y: ( y,  x),
    lambda x, y: (-y, -x),
]

destination = {"1":(47, 30), "2":(29, 59), "3":(56, 35)}

def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])

for transform in transforms:
    p1, p2, p3 = (transform(*graph_key_id[n]) for n in "123")
    if sub(p2, p1) == sub(destination["2"], destination["1"]) and \
       sub(p3, p1) == sub(destination["3"], destination["1"]):
        break
       
x1, y1 = transform(*graph_key_id["1"])
ox, oy = destination["1"][0] - x1, destination["1"][1] - y1

x, y = transform(*graph_key_id["2026"])
print((x + ox, y + oy))
