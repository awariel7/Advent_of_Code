with open("data6.txt", "r") as file:
  lines = [line.rstrip() for line in file]

time_list = lines[0].split(":")[1].split()
distance_list = lines[1].split(":")[1].split()
print(time_list, distance_list)

result: int = 1
i = 0
while i < len(time_list):
    # int(time_list[i])  = total available time
    count_of_ways_to_win = 0
    time_of_hold = 0
    distance = 0
    max_time = int(time_list[i])
    while time_of_hold <= max_time:
        distance = (max_time - time_of_hold) * time_of_hold
        if distance > int(distance_list[i]):
            count_of_ways_to_win += 1
            time_of_hold += 1
        else:
            time_of_hold += 1
    result *= count_of_ways_to_win
    i += 1

print(result)
