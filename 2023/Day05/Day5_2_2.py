with open("data5.txt", "r") as file:
  lines = [line.rstrip() for line in file]
li = 0
result = 0
seeds = ''
seed_to_soil = []
soil_to_fertilizer = []
fertilizer_to_water = []
water_to_light = []
light_to_temperature = []
temperature_to_humidity = []
humidity_to_location = []
headers = {"seed-to-soil map": seed_to_soil, "soil-to-fertilizer map": soil_to_fertilizer, "fertilizer-to-water map": fertilizer_to_water}
headers["water-to-light map"] = water_to_light
headers["light-to-temperature map"] = light_to_temperature
headers["temperature-to-humidity map"] = temperature_to_humidity
headers["humidity-to-location map"] = humidity_to_location

while li < len(lines):
    split_part = lines[li].split(':')
    if split_part[0] == 'seeds':
        seeds = split_part[1]
    elif split_part[0] in headers:
        i = li + 1
        temp_list = []
        while lines[i] != "":
            temp_list.append(lines[i])
            i += 1
            if i == len(lines):
                break
        headers[split_part[0]] = temp_list
    li += 1
print(seeds)
print(headers)
locations = []
seed_location = {}
seeds_list = seeds.split()
sli = 0
new_seeds_list = []
"""while sli < len(seeds_list):
    s1 = int(seeds_list[sli])
    s2 = int(seeds_list[sli + 1])
    new_seeds_list.append(s1)
    new_seeds_list.append(s2)
    sli += 2
for s in new_seeds_list:"""
seed_num = 3339500051
    # result = 0
for k in headers:
    acc_list = headers.get(k)
    for i in acc_list:
        work_list = i.split()
        soil = int(work_list[0])
        seed = int(work_list[1])
        final = int(work_list[2])
        if (seed_num < seed + final) and (seed_num >= seed):
            seed_num = seed_num - seed + soil
            break
        else:
            None
locations.append(seed_num)
    # seed_location[s] = seed_num
# print(soil_seed_dict)
print(locations)
locations.sort()
print(locations)
"""min_location = 490368074
max_location = 490368077# locations[0]
min_seed_of_range = 3327654041
start_seed = 3354566624 # seed_location.key(max_location)
seed_num2 = 0
while min_location < max_location:
    for k in headers:
        acc_list = headers.get(k)
        for i in acc_list:
            work_list = i.split()
            soil = int(work_list[0])
            seed = int(work_list[1])
            final = int(work_list[2])
            if (seed_num2 < seed + final) and (seed_num2 >= seed):
                seed_num2 = seed_num2 - seed + soil
                break
            else:
                None
    if seed_num2 < min_location:
        min_location = seed_num2
    else:
        None
print(min_location)"""







