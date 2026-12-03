def get_distance(route, track):
    current_pos = 0
    distance = 0
    for i in route:
        new_pos = track.find(i, current_pos + 1, len(track))
        if new_pos == -1 or not new_pos:
            distance += len(track) - current_pos
            current_pos = 0
            new_pos = track.find(i, current_pos, len(track))
        distance += new_pos - current_pos
        current_pos = new_pos
    return distance
# TODO: track consists only of roygbv, so we need to simplify the solution?
#track = 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'
track = 'roygbv'
# read file
with open("input.txt", "r") as file:
    l = [line.rstrip() for line in file]
route = l[0]
d = get_distance(route, track)
#3743
print(f"Part1: {d}")
# Part 2
# rearrange route for the furthest distance
distance_dict = {
    'r': 6,
    'v': 5,
    'b': 4,
    'g': 3,
    'y': 2,
    'o': 1
}
new_route = sorted(route, key=distance_dict.get, reverse=True)
d2 = get_distance(new_route, track)
# 6241
print(f'Part2: {d2}')
