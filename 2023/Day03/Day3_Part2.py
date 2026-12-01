import re
"""
t_1 t t_2
left * right
b_1 b b_2
"""
with open("data3.txt", "r") as file:
  lines = [line.rstrip() for line in file]
li = 0
result = 0
spec = ["@", "_", ".", "!", "#", "$", "%", "&", "*", "+", "=", "/"]
regex = re.compile(r'\d+')
current_gear_ratio = 1
total_gear_ratio = 0
while li < len(lines):
  # number = first_task(lines[li])

  star_lists = []
  pattern = re.compile(r'[*]')
  for match in pattern.finditer(lines[li]):
    start = match.start()
    end = match.end()
    # number = match.group()
    # print(f"Number {number} found at position: {start} to {end-1}")
    star_lists.append([start])
  print(star_lists)
  # rows
  if li > 0:
    index_top = li-1
  else:
    index_top = 0
  if li+1 >= len(lines):
    index_bottom = li
  else:
    index_bottom = li+1
  for s in star_lists:
    num_t_1 = ''
    num_t = ''
    num_t_2 = ''
    num_l = ''
    num_r = ''
    num_b_1 = ''
    num_b = ''
    num_b_2 = ''
    star_pos = int(s[0])
    if li == 0:
      t_1 = ''
      t = ''
      t_2 = ''
    else:
      t_1 = lines[index_top][star_pos - 1:star_pos]
      t = lines[index_top][star_pos:star_pos+1]
      t_2 = lines[index_top][star_pos+1:star_pos+2]
    left = lines[li][star_pos-1:star_pos]
    right = lines[li][star_pos+1:star_pos+2]
    if li == len(lines)-1:
      b_1 = ''
      b = ''
      b_2 = ''
    else:
      b_1 = lines[index_bottom][star_pos-1:star_pos]
      b = lines[index_bottom][star_pos:star_pos+1]
      b_2 = lines[index_bottom][star_pos+1:star_pos+2]
    if t_1.isdigit():
      i = 1
      num_t_1 = t_1
      next = lines[index_top][star_pos - 1 - i]
      while next not in spec:
        i += 1
        num_t_1 = next + num_t_1
        if star_pos - 1 - i < 0:
          break
        next = lines[index_top][star_pos - 1 - i]
    if t.isdigit():
      i = 0
      num_t = t
      next_left_t = lines[index_top][star_pos - 1]
      while next_left_t not in spec:
        i += 1
        num_t = next_left_t + num_t
        if star_pos - 1 - i < 0:
          break
        next_left_t = lines[index_top][star_pos - 1 - i]
      next_right_t = lines[index_top][star_pos + 1]
      i = 0
      while next_right_t not in spec:
        i += 1
        num_t = num_t + next_right_t
        if star_pos + 1 + i >= len(lines[index_top]):
          break
        next_right_t = lines[index_top][star_pos + 1 + i]
    if t_2.isdigit():
      i = 1
      num_t_2 = t_2
      next = lines[index_top][star_pos + 1 + i]
      while next not in spec:
        i += 1
        num_t_2 = num_t_2 + next
        if star_pos + 1 + i >= len(lines[index_top]):
          break
        next = lines[index_top][star_pos + 1 + i]
    if left.isdigit():
      i = 1
      num_l = left
      next = lines[li][star_pos - 1 - i]
      while next not in spec:
        i += 1
        num_l = next + num_l
        if star_pos - 1 - i < 0:
          break
        next = lines[li][star_pos - 1 - i]
    if right.isdigit():
      i = 1
      num_r = right
      next = lines[li][star_pos + 1 + i]
      while next not in spec:
        i += 1
        num_r = num_r + next
        if star_pos + 1 + i >= len(lines[li]):
          break
        next = lines[li][star_pos + 1 + i]
    if b_1.isdigit():
      i = 1
      num_b_1 = b_1
      next = lines[index_bottom][star_pos - 1 - i]
      while next not in spec:
        i += 1
        num_b_1 = next + num_b_1
        if star_pos - 1 - i < 0:
          break
        next = lines[index_bottom][star_pos - 1 - i]
    if b.isdigit():
      i = 0
      num_b = b
      next_left_b = lines[index_bottom][star_pos - 1]
      while next_left_b not in spec:
        i += 1
        num_b = next_left_b + num_b
        if star_pos - 1 - i < 0:
          break
        next_left_b = lines[index_bottom][star_pos - 1 - i]
      i = 0
      next_right_b = lines[index_bottom][star_pos + 1]
      while next_right_b not in spec:
        i += 1
        num_b = num_b + next_right_b
        if star_pos + 1 + i >= len(lines[index_bottom]):
          break
        next_right_b = lines[index_bottom][star_pos + 1 + i]
    if b_2.isdigit():
      i = 1
      num_b_2 = b_2
      next = lines[index_bottom][star_pos + 1 + i]
      while next not in spec:
        i += 1
        num_b_2 = num_b_2 + next
        if star_pos + 1 + i >= len(lines[index_bottom]):
          break
        next = lines[index_bottom][star_pos + 1 + i]
    # print(num_t_1, num_t, num_t_2, num_l, num_r, num_b_1, num_b, num_b_2)
    total_result_list = []
    if num_t != "":
      total_result_list.append(num_t)
    else:
      total_result_list.append(num_t_1)
      total_result_list.append(num_t_2)
    if num_b != "":
      total_result_list.append(num_b)
    else:
      total_result_list.append(num_b_1)
      total_result_list.append(num_b_2)
    total_result_list.append(num_l)
    total_result_list.append(num_r)
    print("line:", li, total_result_list)
    filtered_list = [item for item in total_result_list if item]

    # Reducing the list to the first two elements
    reduced_list = filtered_list[:2]
    print(reduced_list)
    current_gear_ratio = 0
    if len(reduced_list) > 1:
      current_gear_ratio = int(reduced_list[0]) * int(reduced_list[1])
      print(current_gear_ratio)
    total_gear_ratio += current_gear_ratio
    print(total_gear_ratio)
    # get_numbers(t_1, t, t_2, left, star_pos, right, b_1, b, b_2, lines[index_top], lines[li], lines[index_bottom])
  li += 1
print(result)
# 87 605 697
# 87 605 697