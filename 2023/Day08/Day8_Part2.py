with open("data8.txt", "r") as file:
  lines = [line.rstrip() for line in file]

route = lines[0]
instr = {}
i = 2
while i < len(lines):
    info = lines[i].split("=")
    tag = info[0].strip()
    variants = info[1].split(",")
    (l, r) = (variants[0].strip(" ("), variants[1].strip(")").strip(" "))
    instr[tag] = (l, r)
    i += 1

list_of_current_sets = []
current_dict = {}
# all routes, ends with A
for i in instr:
    k = instr.get(i)
    if i[2] == "A":
        current_dict[i] = k
#print(current_dict)
steps = 1
for i in route*100:
    steps += 1
    if i == "L":
        for i in current_dict:
            res = current_set[0]
    else:
        res = current_set[1]
    if res == end:
        break
    current_set = instr[res]
    print(res, i, current_set, steps)
print(len(route))
# print(route)
# print(instr)