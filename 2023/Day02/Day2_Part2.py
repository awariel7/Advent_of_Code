#sum of possible games if only 12 red cubes, 13 green cubes, and 14 blue cubes
power_of_games = 0
with open("data2.txt", "r") as file:
  for line in file:
    print(line)
    i = 0
    (game_id, game_result) = line.split(':')
    game_result_list = game_result.split(';')
    game_num = int(game_id.replace('Game ', ''))
    red_res = 0
    red_max = 0# max
    green_res = 0
    green_max = 0# max
    blue_res = 0
    blue_max = 0#max
    power = 1
    while i < len(game_result_list):
      res = game_result_list[i]
      if "red" in res:
        red_res = int(res[res.index('red')-3:res.index('red')-1])
        if red_res > red_max:
          red_max = red_res
      if "green" in res:
        green_res = int(res[res.index('green')-3:res.index('green')-1])
        if green_res > green_max:
          green_max = green_res
      if "blue" in res:
        blue_res = int(res[res.index('blue')-3:res.index('blue')-1])
        if blue_res > blue_max:
          blue_max = blue_res
        # print(red_res)
      else:
        None
      print(game_num, red_res, green_res, blue_res, red_max, green_max, blue_max)
      i = i+1
    power_of_games += red_max*green_max*blue_max
    print(power_of_games)
print(power_of_games)