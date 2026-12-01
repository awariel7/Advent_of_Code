import re
def search_spec(top, bottom, left, right):
  res = 0
  if (regex.search(top) != None):
    res += 1
  elif (regex.search(bottom) != None):
    res += 1
  elif (regex.search(left) != None):
    res += 1
  elif (regex.search(right) != None):
    res += 1
  return(res)
with open("data3.txt", "r") as file:
  lines = [line.rstrip() for line in file]
li = 0
result = 0
regex = re.compile(r'[@_!#$%^&*\(\)<>?/\}\{\~:\+\-=\[\]]')
while li < len(lines):
  # number = first_task(lines[li])
  number_lists = []
  pattern = re.compile(r'\d+')
  for match in pattern.finditer(lines[li]):
    start = match.start()
    end = match.end()
    number = match.group()
    # print(f"Number {number} found at position: {start} to {end-1}")
    number_lists.append([number, start])
  # print(number_lists)
  if li > 0:
    index_top = li-1
  else:
    index_top = 0
  if li+1 >= len(lines):
    index_bottom = li
  else:
    index_bottom = li+1
  for l in number_lists:
    if l[1]-1 < 0:
      pos1 = 0
    else:
      pos1 = l[1]-1
    if pos1 == 0 and l[1]-1 < 0:
      if pos1 + len(l[0])+1 > len(lines[li]):
        pos2 = -1
        pos22 = len(lines[li])-1
      else:
        pos2 = pos1 + len(l[0])+1
        pos22 = pos1 + len(l[0])
    else:
      test1 = pos1 + len(l[0])+2
      test2 = len(lines[li])
      if pos1 + len(l[0])+2 >= len(lines[li]):
        pos2 = -1
        pos22 = len(lines[li])-1
      else:
        pos2 = pos1 + len(l[0])+2
        pos22 = pos1 + len(l[0])+1
    top = lines[index_top]
    top_check_part = top[pos1: pos2]
    bottom = lines[index_bottom]
    bottom_check_part = bottom[pos1: pos2]
    left_check_part = lines[li][pos1]
    right_check_part = lines[li][pos22]
    total = search_spec(top_check_part, bottom_check_part, left_check_part, right_check_part)
    res_num = int(l[0])
    # print(int(l[0]))
    if total > 0:
      result += int(l[0])
      # print("add", int(l[0]))
      # print(result)
    else:
      print("skip", "line", li, "value", int(l[0]))
      print(result)
  #result += number
  #print(lines[li], number, result)
  li += 1
print(result)
# 497561
# 538922
# 540212
