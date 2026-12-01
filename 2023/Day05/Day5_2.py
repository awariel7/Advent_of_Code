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


rev_headers = {"humidity-to-location map": humidity_to_location, "temperature-to-humidity map":temperature_to_humidity, "light-to-temperature map":light_to_temperature}
rev_headers["water-to-light map"] = water_to_light
rev_headers["fertilizer-to-water map"] = fertilizer_to_water
rev_headers["soil-to-fertilizer map"] = soil_to_fertilizer
rev_headers["seed-to-soil map"] = seed_to_soil

while li < len(lines):
    split_part = lines[li].split(':')
    if split_part[0] == 'seeds':
        seeds = split_part[1]
    elif split_part[0] in rev_headers:
        i = li + 1
        temp_list = []
        while lines[i] != "":
            temp_list.append(lines[i])
            i += 1
            if i == len(lines):
                break
        rev_headers[split_part[0]] = temp_list
        headers[split_part[0]] = temp_list
    li += 1
print(seeds)
print(rev_headers)
print(headers)
locations = []
seeds_list = seeds.split()
min_start_value = 0
min_start_range = 10834440
# Find the range for seeds with lowest location
# start from the latest table in almanach
for k in rev_headers:
    acc_list = rev_headers.get(k)
    for i in acc_list:
        work_list = i.split()
        soil = int(work_list[0])
        seed = int(work_list[1])
        seed_range = int(work_list[2])
        if (soil >= min_start_value) and (soil + seed_range <= min_start_value + min_start_range):
            min_start_value = seed
            min_start_range = seed_range
            break
        elif (soil <= min_start_value) and (soil + seed_range >= min_start_value + min_start_range):
            min_start_value = seed
            min_start_range = seed_range
            break
        elif (soil <= min_start_value) and (soil + seed_range <= min_start_value + min_start_range):
            min_start_value = seed
            min_start_range = seed_range
        else:
            None
req_seeds_range = [min_start_value, 3354566623]
print(req_seeds_range)
for s in req_seeds_range:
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

    Seed_loc = {s:seed_num}
# print(soil_seed_dict)
print(locations)
locations.sort()
min_location =
for p in




