import math

test_seed = "abcde"
test_password_start = 60
test_password_length = 8

seed = "nrjgmfpv"
password_start = 1492
password_length = 16

iterations_needed = 0
max_index = password_start + password_length
current_len = len(seed)
count = 1

while current_len < max_index:
    current_len += count
    iterations_needed += 1
    count += 1

#print(current_len)
#print(iterations_needed)

for start, steps in enumerate(range(1, iterations_needed + 1)):
    addon = ""
    for j in range(start, start + steps):
        addon += seed[j]
    seed += addon[::-1]
    #print(seed)

password = seed[password_start - 1: max_index - 1 :]
print(password)

# Part 2
seed = "nrjgmfpv"
offset = 100000000000000
l = len(seed)
password = ""
for i in range(password_length):
    p = offset + password_start - 1 + i
    while p >= l:
        n = (1 + math.isqrt(8 * (p - l) + 1)) // 2
        k = p - (l + n * (n - 1) // 2)
        p = 2*n - 2 - k
    password += seed[p]

print(f"Offset Password: {password}")
