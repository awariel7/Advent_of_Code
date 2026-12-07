# read file
with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

conn_dict = {}
# Connections dictionary
for line in lines:
    n = line.split('-')
    if n[0] not in conn_dict.keys():
        conn_dict[n[0]] = set()
    nums2 = n[1].split(',')
    for k in nums2:
        conn_dict[n[0]].add(k)
        if k not in conn_dict.keys():
            conn_dict[k] = set()
            conn_dict[k].add(n[0])
        else:
            conn_dict[k].add(n[0])

# remove lanterns from the border until only one lantern left
new_d = {}
removed = set()
# final length
new_d_k = len(conn_dict.keys())
while new_d_k > 1:
    new_d = {}
    for k, v in conn_dict.items():
        if len(v) < 4:
            removed.add(k)
        else:
            new_d[k] = v
    for k, v in new_d.items():
        conn_dict[k] = v.difference(removed)
    new_d_k = len(new_d.keys())
for k, v in new_d.items():
    res = k
#print(f'Part 1: {res}')

# Part 2

conn_dict2 = {}
# Connections dictionary 2
for line in lines:
    n = line.split('-')
    if n[0] not in conn_dict2.keys():
        conn_dict2[n[0]] = set()
    nums2 = n[1].split(',')
    for k in nums2:
        conn_dict2[n[0]].add(k)
        if k not in conn_dict2.keys():
            conn_dict2[k] = set()
            conn_dict2[k].add(n[0])
        else:
            conn_dict2[k].add(n[0])

coordinates_dict = {}
for k, v in conn_dict2.items():
    if len(v) == 2:
        coordinates_dict[k] = (0, 0)
        i = 1
        j = 0
        for v1 in v:
            coordinates_dict[v1] = (i, j)
            i = 0
            j = 1
        break

# x axis
x_axis = 2
lantern = None
for k, v in coordinates_dict.items():
    if v == (1, 0):
        lantern = k
        break
neighbours = len(conn_dict2[lantern])
while neighbours != 2:
    # current set of neighbours
    n_v = conn_dict2[lantern]
    # prev_coordinates
    i = coordinates_dict[lantern][0]
    j = coordinates_dict[lantern][1]
    for n in n_v:
        if len(conn_dict2[n]) < 4 and n not in coordinates_dict:
            coordinates_dict[n] = (i + 1, j)
            x_axis += 1
            lantern = n
            neighbours = len(conn_dict2[lantern])
            break
# y axis
y_axis = 2
lantern = None
for k, v in coordinates_dict.items():
    if v == (0, 1):
        lantern = k
        break
neighbours = len(conn_dict2[lantern])
while neighbours != 2:
    # current set of neighbours
    n_v = conn_dict2[lantern]
    # prev_coordinates
    i = coordinates_dict[lantern][0]
    j = coordinates_dict[lantern][1]
    for n in n_v:
        if len(conn_dict2[n]) < 4 and n not in coordinates_dict:
            coordinates_dict[n] = (i, j+1)
            y_axis += 1
            lantern = n
            neighbours = len(conn_dict2[lantern])
            break
print(coordinates_dict)
grid_dict = {}
for k, v in coordinates_dict.items():
    grid_dict[v] = k


print(coordinates_dict)
print(x_axis, y_axis)

for i in range(1, y_axis):
    for j in range(1, x_axis):
        n1 = grid_dict[(i-1, j)]
        n2 = grid_dict[(i, j-1)]
        n3 = set()
        n3.add(grid_dict[(i-1, j-1)])
        next_lantern_set = conn_dict2[n1].intersection(conn_dict2[n2]).difference(n3)
        next_lantern = str(next_lantern_set.pop())
        grid_dict[(i, j)] = next_lantern
        coordinates_dict[next_lantern] = (i, j)

'''
The light with ID 1 goes at coordinates 47,30.
The light with ID 2 goes at coordinates 29,59.
The light with ID 3 goes at coordinates 56,35.
'''
l1 = (47, 30)
l2 = (29, 59)
l3 = (56, 35)
my_l1 = coordinates_dict['1']
my_l2 = coordinates_dict['2']
my_l3 = coordinates_dict['3']

my_l2026 = coordinates_dict['2026']
print(f'1: {my_l1}, 2: {my_l2}, 3: {my_l3}, 2026:{my_l2026}')
v12 = (l2[0] - l1[0], l2[1] - l1[1])
v13 = (l3[0] - l1[0], l3[1] - l1[1])
my_v12 = (my_l2[0] - my_l1[0], my_l2[1] - my_l1[1])
my_v13 = (my_l3[0] - my_l1[0], my_l3[1] - my_l1[1])
print(v12, my_v12, v13, my_v13)

my_v1_2026 = (my_l2026[0] - my_l1[0], my_l2026[1] - my_l1[1])
v1_2026 = (-my_v1_2026[1] + l1[0], my_v1_2026[0] + l1[1])


print(my_v1_2026, v1_2026)
print(f'Part 2: {v1_2026}')

'''
TODO: Generalize coordinate transformation in Part 2.
Current solution uses a hardcoded rotation (-y, x), which depends on the initial grid orientation.

how many possible grid orientations are there? 4?

Result for my input 27,49
'''