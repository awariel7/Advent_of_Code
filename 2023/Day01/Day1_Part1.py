def first_task(string):
  test = string
  test_len = len(test)
  i = 0
  final_result = ''
  while i < test_len:
      if test[i].isdigit():
          final_result += test[i]
      else:
          None
      i += 1
  result_len = len(final_result)
  return int(final_result[0] + final_result[result_len-1])

with open("data.txt", "r") as file:
  lines = [line.rstrip() for line in file]
print(lines[0])
li = 0
result = 0
while li < len(lines):
  number = first_task(lines[li])
  result += number
  print(lines[li], number, result)
  li += 1
print(result)