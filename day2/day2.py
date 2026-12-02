def calcDistance(instructions):
    distances = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    distance = 0

    previous = 'r'
    for instruction in instructions:
        step = (distances[instruction] - distances[previous]) % 6
        if step == 0:
            distance += 6
        else:
            distance += step
        previous = instruction
    return distance


with open("input.txt") as f:
    instructions = f.read().strip()


sortOrder = {'r': 0, 'v': 1, 'b': 2, 'g': 3, 'y': 4, 'o': 5}
manipulated = sorted(instructions, key=sortOrder.get)
print(f"Normal Distance = {calcDistance(instructions)}")
print(f"Maximum Distance = {calcDistance(manipulated)}")



