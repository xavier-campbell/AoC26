file = open("input.txt")

inputs = file.read().strip().split("\n")

file.close()

frequency = {};

for input in inputs:
    if input in frequency:
        frequency[input] += 1;
    else:
        frequency.update({input : 1})

most_frequent = [int(k) for k,v in sorted(frequency.items(), key=lambda x:x[1], reverse=True)]

result_most_common = most_frequent[0] * most_frequent [1] * most_frequent[2]
print(result_most_common) 

length = len(most_frequent)
result_least_common = most_frequent[length - 1] * most_frequent[length - 2] * most_frequent[length - 3]
print(result_least_common)
