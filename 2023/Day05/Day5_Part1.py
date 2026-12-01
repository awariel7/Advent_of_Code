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
seeds_list = seeds.split()
for s in seeds_list:
    seed_num = int(s)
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
# print(soil_seed_dict)
print(locations)
locations.sort()
print(locations)




