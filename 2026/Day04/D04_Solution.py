import itertools

# read file
with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

# print(lines)
q = ('?')
# Part 1: мерзкое решение с перебором
instructions_count = 0
for l in lines:
    #print(l)
    chars = set(l)
    #print(chars)
    # сначала правила составления строки
    # запомнить, где в строке буквы, а не ?
    rules_set = set()
    for i in range(0, len(l)):
        if l[i] != '?':
            rules_set.add((l[i], i))
    # нет ничего, кроме ? или одного символа - одна инструкция
    if len(chars.difference(q)) in (0, 1):
        instructions_count += 1
    # вообще нет знаков вопроса - считаем инструкцию как кол-во уникальных символов в строке
    # корректно ли это?
    # bbrbbrbbr - 2 символа, но 3 инструкции
    # только если длина строки совпадает с количеством символов
    elif chars.intersection(q) == set() and len(chars) == len(l):
        instructions_count += len(chars)
    else:
        ss = ''
        check = False
        # из символов составлять строку и проверять, удовлетворяет ли она правилам маски
        for k in range(len(chars.difference(q)), len(l) + 1):
            for item in itertools.product(chars.difference(q), repeat=k):
                #print(''.join(item))
                ss = ''.join(item)
                t = ss * (len(l)//k + 1)
                t = t[:len(l)]
                rule_counter = 0
                for rule in rules_set:
                    letter = rule[0]
                    pos = rule[1]
                    if l[pos] == t[pos]:
                        rule_counter += 1
                if rule_counter == len(rules_set):
                    instructions_count += len(ss)
                    check = True
                    break
            if check:
                break

print(f'Part 1: {instructions_count}')

# Part 2: улучшенное решение без составления подстроки
# TODO: сделать универсальное решение для 1 и 2 части
instructions_count2 = 0
big_barcode = ''
for l in lines:
    big_barcode += l
# работаем только с правилами составления строки
rules_set = set()
for i in range(0, len(big_barcode)):
    if big_barcode[i] != '?':
        rules_set.add((big_barcode[i], i))

chars = set(big_barcode)
# а что если смотреть только на позиции символов
#  начинаем проверку с минимальной последовательности из 6 уникальных символов
for k in range(len(chars.difference(q)), len(big_barcode) + 1):
    d = {}
    # для каждого k
    # ключ - остаток от деления позиции на k
    # значение - символ, который должен находится на этой позиции по текущим правилам составления строки
    # смотрим все инструкции к строке
    r_count = 0
    for rule in rules_set:
        r = rule[1]%k
        # если на такой же позиции по новому правилу стоит не тот же самый символ
        # правила не прошли, надо смотреть другую длину подпоследовательности k
        if r in d and rule[0] != d.get(r):
            break
        else:
            d[r] = rule[0]
            r_count += 1
    # если удалось пройти все правила без повторов для текущей длины k
    # значит нашли минимальную длину последовательности
    # она же нужное количество инструкций
    if r_count == len(rules_set):
        instructions_count2 = k
        break

print(f'Part 2: {instructions_count2}')