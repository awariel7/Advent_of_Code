# read file
with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

freq_dict = {}
for l in lines:
    if l in freq_dict.keys():
        freq_dict[l] += 1
    else:
        freq_dict[l] = 1
# 3 most common
c = 0
res = 1
for k in sorted(freq_dict, key=freq_dict.get, reverse=True):
    res *= int(k)
    c += 1
    if c == 3:
        break
#test 186276
# input 609261609
print(f"Part1: {res}")
# 3 least common
c = 0
res = 1
for k in sorted(freq_dict, key=freq_dict.get, reverse=False):
    res *= int(k)
    c += 1
    if c == 3:
        break
print(f'Part2: {res}')
