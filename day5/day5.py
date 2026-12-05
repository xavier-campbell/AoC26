buttons = ["", "bksp", "2", "9", "0->4", "*9", "/2", "oct", "*6", "1->9"]
test_buttons = ["", "9", "*9", "/2", "1->9", "oct", "bksp"]

def handle_test_buttons(button, num):
    if button == "9":
        num = str(int(num))
        num += "9"
    elif button == "":
        return num
    elif button == "bksp":
        num = num[:len(num) - 1]
        if num == "":
            return "0"
    elif button == "1->9":
        num = num.replace("1", "9")
    elif button == "*9":
        num = str(int(num) * 9)
    elif button == "/2":
        num = str(int(num) // 2)
    elif button == "oct":
        num = str(oct(int(num))[2:])
    return num

def handle_button(button, num):
    if button == "2":
        num = str(int(num))
        num += "2"
    elif button == "9":
        num = str(int(num))
        num += "9"
    elif button == "":
        return num
    elif button == "bksp":
        num = num[:len(num) - 1]
        if num == "":
            return "0"
    elif button == "0->4":
        num = num.replace("0", "4")
    elif button == "*9":
        num = str(int(num) * 9)
    elif button == "/2":
        num = str(int(num) // 2)
    elif button == "oct":
        num = oct(int(num))[2:]
    elif button == "*6":
        num = str(int(num) * 6)
    elif button == "1->9":
        num = num.replace("1", "9")
    return num 

# Part 1
reachable_nums = []
for first in buttons:
    for second in buttons:
        for third in buttons:
            num = "0"
            num = handle_button(first, num)
            num = handle_button(second, num)
            num = handle_button(third, num)
            reachable_nums.append(int(num))

print(sum(set(reachable_nums)))

# Part 2
seen = set({0})
to_explore = ["0"]

for start in to_explore:
    num = start
    for button in buttons:
        result = handle_button(button, num)
        if len(result) > 4 or int(result) in seen:
            continue
        else:
            seen.add(int(result))
            to_explore.append(result)

print(sum(seen))
