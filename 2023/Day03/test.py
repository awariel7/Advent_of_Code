import re
with open("test.txt", "r") as file:
  lines = [line.rstrip() for line in file]
li = 0
string_index = 0
while li < len(lines):
    number_lists = []
    pattern = re.compile(r'\d+')
    for match in pattern.finditer(lines[li]):
        start = match.start()
        end = match.end()
        number = match.group()
        # print(f"Number {number} found at position: {start} to {end-1}")
        number_lists.append([number, start])
    print(number_lists)
    li += 1