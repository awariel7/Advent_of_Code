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

start = "AAA"
end = "ZZZ"
current_set = instr["AAA"]
res = ""
steps = 1
for i in route*100:
    steps += 1
    if i == "L":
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