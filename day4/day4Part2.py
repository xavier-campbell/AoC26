with open("input.txt") as f:
    input = f.read().replace("\n", "")

def smallest_run(barcode):
    for run_length in range(1, len(barcode) + 1):
        run = {}
        ok = True
        for i, char in enumerate(barcode):
            if char == "?":
                continue
            if run.setdefault(i % run_length, char) != char:
                ok = False
                break
        if ok:
            return run_length

print(smallest_run(input))
