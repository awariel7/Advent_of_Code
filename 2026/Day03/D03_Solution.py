
# read file
with open("input.txt", "r") as file:
    forest_map = [line.rstrip() for line in file]
squares = 0
len1 = len(forest_map)
for i in range(0, len1):
    for j in range(0, len1):
        if forest_map[i][j] == '#':
            for k in range(1, len1):
                if ( j + k < len1
                        and i + k < len1
                        and forest_map[i][j + k] == '#'
                        and forest_map[i][j + k] == '#'
                        and forest_map[i+k][j] == '#'
                        and forest_map[i+k][j + k] == '#'):
                    squares += 1
# 340
print(f"Part1: {squares}")
# Part 2
# TODO: how to calc without full check?
squares_with_rotated = 0
for i in range(0, len1):
    for j in range(0, len1):
        if forest_map[i][j] == '#':
            for k in range(1, len1):
                for n in range(0, len1):
                    if (j + k < len1 and i + k < len1 and i + k + n < len1
                            and j - n >= 0
                            and forest_map[i + n][j + k] == '#'
                            and forest_map[i + k][j - n] == '#'
                            and forest_map[i + k + n][j + k - n] == '#'):
                        squares_with_rotated += 1
print(f"Part2: {squares_with_rotated}")
