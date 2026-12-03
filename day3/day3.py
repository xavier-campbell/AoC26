with open("input.txt", "r") as f:
    input = f.read().strip().splitlines()

rows = len(input)
cols = len(input[0])

marks = [(row, col) for row in range(rows) for col in range(cols) if input[row][col] == "#"]

square_count = 0

for (r1, c1) in marks:
    for (r2, c2) in marks:
        if (r1, c1) == (r2, c2):
            continue
        dr = r2 - r1
        dc = c2 - c1
        if (r1 + dc, c1 - dr) in marks and (r2 + dc, c2 - dr) in marks:
            square_count += 1


final_count = square_count // 4
print(final_count)
