# with open("input.txt", "r") as file:
# open text file in read mode
text_file = open("input.txt", "r")

# read whole file to a string
instruction = text_file.read()

# close file
text_file.close()
# instruction = line.rstrip() for line in file
print(instruction)
i = 0
test_len = len(instruction)
result_floor = 0
basement_index = 0
while i < test_len:
  if instruction[i] == "(":
    result_floor += 1
  else:
    result_floor -= 1
    if result_floor == -1:
      basement_index = i + 1
      break
  i += 1
print(basement_index)