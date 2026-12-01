def hand_of_card(card):
    freq = {}
    J_freq = {}
    J_value = 0
    # Iterate over each character in the string
    for char in card:
        # Increment the frequency count for the character in the dictionary
        if char == "J":
            J_value += 1
            J_freq[char] = J_freq.get(char, 0) + 1
        else:
            freq[char] = freq.get(char, 0) + 1
    max_value = max((value for key, value in freq.items() if key not in 'J'), default=-1)
    if max_value == -1:
        freq = J_freq
    if J_value != 0 and max_value != -1:
        for k in freq:
            v = freq.get(k)
            if v == max_value:
                freq[k] = v + J_value
                break
    if len(freq) == 1:
        # Five of a kind
        return card_set_ranks["Five of a kind"]
    elif len(freq) == 2:
        for i in freq:
            if freq[i] == 4:
                return card_set_ranks["Four of a kind"]
        return card_set_ranks["Full house"]
    elif len(freq) == 3:
        for i in freq:
            if freq[i] == 3:
                return card_set_ranks["Three of a kind"]
        return card_set_ranks["Two pair"]
    elif len(freq) == 4:
        return card_set_ranks["One pair"]
    elif len(freq) == 5:
        return card_set_ranks["High card"]


with open("data7.txt", "r") as file:
  lines = [line.rstrip() for line in file]
card_ranks = {"A": 14, "K": 13, "Q": 12, "J": 1, "T": 10, "9": 9, "8": 8, "7": 7, "6": 6, "5": 5, "4": 4, "3": 3, "2": 2}
card_set_ranks = {"Five of a kind": 7, "Four of a kind": 6, "Full house": 5, "Three of a kind": 4, "Two pair": 3, "One pair": 2, "High card": 1}
new_card_list = []
# print(card_dict)
for i in lines:
    j = 0
    card_info = i.split()
    card = card_info[0]
    bid = int(card_info[1])
    hand = hand_of_card(card)
    new_card = hand * 100000000000
    p = len(card) * 2 - 2
    while j < len(card):
        face = card[j]
        it = 10 ** p
        new_card += card_ranks[face] * it
        j += 1
        p -= 2
    new_card_list.append((new_card, bid, card))
print(lines)
print(new_card_list)
new_card_list.sort()
print(new_card_list)
i = 0
order = 1
result = 0
while i < len(new_card_list):
    bid = new_card_list[i][1]
    result += bid*order
    order += 1
    i += 1
print(result)


