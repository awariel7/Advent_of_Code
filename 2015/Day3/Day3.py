# from collections import Counter
import numpy as np


def add_new_edge(node1, node2, weight=1):
    # Add the edge from node1 to node2
    list_of_edges.append([node1, node2, weight])


text_file = open("input3.txt", "r")
# read whole file to a string
instruction = text_file.read()
# close file
text_file.close()
# instruction = line.rstrip() for line in file
print(instruction)
i = 0
x = 0
y = 0
directions_dict = {"^": "v", "v": "^", "<": ">", ">": "<"} #v^<>
list_of_edges = [] # initiate
add_new_edge(x, y, 1)
while i < len(instruction):
    if instruction[i] == "^":
        y += 1
    elif instruction[i] == "v":
        y -= 1
    elif instruction[i] == ">":
        x += 1
    else:
        x -= 1
    add_new_edge(x, y, 1)
    i += 1

print(list_of_edges)
print("Unique elements are- ", np.unique(list_of_edges))
print("Count of unique elements- ",len(np.unique(list_of_edges)))

