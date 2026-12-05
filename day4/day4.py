with open("input.txt") as f:
    input = f.read().strip().split("\n")

def is_valid(characters, step):
    run = {}
    for index, char in characters.items():
        r = index % step
        if run.setdefault(r, char) != char:
            return False
    return True

instruction_count = 0
letters = ['r', 'o', 'y', 'g', 'b', 'v']
#Colour order is ROYGBV

for barcode in input:
    characters = {}
    seen_letter = False
    for i, char in enumerate(barcode):
        if char != "?":
            seen_letter = True;
            """
            if char in characters.values():
                continue
            else:
                characters.update({i: char})
            """
            characters.update({i:char})

    distinct_letters = len(set(characters.values()))
    if not seen_letter or (distinct_letters == 1):
        instruction_count += 1
    else:
        step = distinct_letters
        while step < len(barcode) and not is_valid(characters, step):
            step += 1
        instruction_count += step


print(instruction_count)

