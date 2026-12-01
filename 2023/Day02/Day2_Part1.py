#sum of possible games if only 12 red cubes, 13 green cubes, and 14 blue cubes
possible_games = 0
red = 12
green = 13
blue = 14
game_dict = {}
game_result_list = {}
with open("data2.txt", "r") as file:
  # lines = [line.rstrip() for line in file]
  for line in file:
    print(line)
    i = 0
    (game_id, game_result) = line.split(':')
    game_result_list = game_result.split(';')
    # print(game_id, game_result_list)
    game_num = int(game_id.replace('Game ', ''))
    red_res = 0
    green_res = 0
    blue_res = 0
    impossible_flag = 0 # all games are possible at start
    while i < len(game_result_list):
      res = game_result_list[i]
      if "red" in res:
        red_res = int(res[res.index('red')-3:res.index('red')-1])
      if "green" in res:
        green_res = int(res[res.index('green')-3:res.index('green')-1])
      if "blue" in res:
        blue_res = int(res[res.index('blue')-3:res.index('blue')-1])
        # print(red_res)
      else:
        None
      if (red_res > red) or (green_res > green) or (blue_res > blue):
        impossible_flag += 1
      print(game_num, red_res, green_res, blue_res)
      i = i+1
    if impossible_flag == 0:
      possible_games += game_num
      print(possible_games)
print(possible_games)
    #file_dict[game_id] = game_result
# print(lines[0:3])
#print(file_dict)
"""
li = 0
result = 0
while li < len(lines):
  number = first_task(lines[li])
  result += number
  print(lines[li], number, result)
  li += 1
print(result)
"""