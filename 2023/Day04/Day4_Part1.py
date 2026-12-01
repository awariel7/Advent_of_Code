total_result = 0
card_result_sum = 0
ci = 1
# cards dictionary
cards_count = {}
while ci <= 194:
    cards_count[ci] = 1
    ci += 1
print(cards_count)
with (open("data4.txt", "r") as file):
  for line in file:
    # print(line)
    i = 0
    card_result_sum = 0
    clear_line = line.replace("\n", "")
    (card_id, card_result) = clear_line.split(':')
    card_result_list = card_result.split('|')
    # print(game_id, game_result_list)
    card_num = int(card_id.replace('Card ', ''))
    winning_numbers = card_result_list[0].split(' ')
    my_numbers = card_result_list[1].split(' ')
    print(card_num, winning_numbers, my_numbers)
    match_count = 0
    while i < len(my_numbers):
        test2 = my_numbers[i]
        if my_numbers[i] == '':
            i += 1
        elif my_numbers[i] in winning_numbers:
            match_count += 1
            if card_result_sum == 0:
                card_result_sum = 1
            else:
            #if (match_count - 1) % 3 == 0:
                card_result_sum *= 2
            i += 1
        else:
            i += 1
    print(card_result_sum, match_count)
    cc = card_num + 1  # for the next cards
    ccv = cards_count.get(card_num)
    # add count
    if match_count > 0:
        if match_count + cc > 194:
            final_card = 194
        else:
            final_card = match_count + cc
        while cc < final_card:
            current_value = cards_count.get(cc)
            cards_count[cc] = current_value + ccv
            cc += 1

    print(cards_count)
    total_result += card_result_sum

print(cards_count)
print("Part 1: ", total_result)

print("Part 2: ", sum(cards_count.values()))
