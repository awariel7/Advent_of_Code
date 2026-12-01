def get_sequence(list):
    curr_list = list
    new_list = []
    i = 1
    test = 0
    next_value = 0
    while i < len(curr_list):
        el = curr_list[i] - curr_list[i-1]
        new_list.append(el)
        i += 1
    for j in new_list:
        if j != 0:
            get_sequence(new_list)
            break
    curr_list.append(list[-1] + new_list[-1])
    # list.append()


with open("data9.txt", "r") as file:
  lines = [line.rstrip() for line in file]

result = 0
for l in lines:
    s = l.split()
    ns = []
    for k in s:
        ns.append(int(k))
    get_sequence(ns)
    result += ns[-1]
print(result)