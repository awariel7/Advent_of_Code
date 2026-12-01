def second_task(string):
  test = string
  test_len = len(test)
  i = 0
  final_result = ''
  while i < test_len:
      str3 = test[i:3+i]# i==0 0:3, i==1 1:4
      str4 = test[i:4+i]
      str5 = test[i:5+i]
      if test[i].isdigit():
        final_result += test[i]
      elif str3 in dict_3.keys():
        key = dict_3.get(str3)
        final_result += str(key)
      elif str4 in dict_4.keys():
        key = dict_4.get(str4)
        final_result += str(key)
      elif str5 in dict_5.keys():
        key = dict_5.get(str5)
        final_result += str(key)
      else:
          None
      i += 1
  result_len = len(final_result)
  return int(final_result[0] + final_result[result_len-1])

# data for checking
dict_3 = {'one':1, "two":2, "six":6}
dict_4 = {'four':4, "five":5, "nine":9}
dict_5 = {'three':3, "seven":7, "eight":8}


with open("data.txt", "r") as file:
  lines = [line.rstrip() for line in file]
li = 0
result = 0
while li < len(lines): # len(lines)
  number = second_task(lines[li])
  result += number
  print(lines[li], number, result)
  li += 1
print(result)


# second_task("fglpbone79fourvrgcmgklbmthree")

"""
print(first_task('1abc2'))
print(first_task('pqr3stu8vwx'))
print(first_task('a1b2c3d4e5f'))
print(first_task('treb7uchet'))
result = first_task('1abc2') + first_task('pqr3stu8vwx') + first_task('a1b2c3d4e5f') + first_task('treb7uchet')
print(result)
"""