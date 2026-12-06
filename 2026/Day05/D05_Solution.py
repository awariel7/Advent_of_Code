import itertools

def calc(i, n):
    if i == '[9]':
        # screen can only display at most four digits
        if len(n) + 1 <= 4:
            n += '9'
            n = str(int(n))
    elif i == '[3]':
        if len(n) + 1 <= 4:
            n += '3'
            n = str(int(n))
    elif i == '[0->4]':
        n = n.replace('0', '4')
    elif i == '[/3]':
        n = str(int(n) // 3)
    elif i == '[*6]':
        test_num = int(n) * 6
        if len(str(test_num)) <= 4:
            n = str(int(n) * 6)
    elif i == '[bksp]':
        if n[:len(n) - 1] == '':
            n = '0'
        else:
            n = n[:len(n) - 1]
    elif i == '[*9]':
        test_num = int(n) * 9
        if len(str(test_num)) <= 4:
            n = str(int(n) * 9)
    elif i == '[oct]':
        m = int(n)
        new_n = str(m % 8)
        m = m // 8
        while m != 0:
            new_n += str(m % 8)
            m = m // 8
        if len(new_n) <= 4:
            n = new_n[::-1]
    elif i == '[1->9]':
        n = n.replace('1', '9')
    elif i == '[/2]':
        n = str(int(n) // 2)
    return n
# read file
with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

operators = lines[0].split(' ')
print(operators)
# Part 1
nums = set()
# start with 0
nums.add('0')
# at most three button presses
for k in range(1, 4):
    for item in itertools.product(operators, repeat=k):
        # always start with 0
        n = '0'
        for i in item:
            n = calc(i, n)
        nums.add(n)

res = 0
for i in nums:
    res += int(i)
print(f'Part 1: {res}')

# Part 2
# every number using the buttons
checked_nums = set()
nums_queue = set()
# start checking with 0
n = '0'
nums_queue.add(n)
while len(nums_queue) != 0:
    n = nums_queue.pop()
    checked_nums.add(n)
    for o in operators:
        k = calc(o, n)
        if k not in checked_nums:
            nums_queue.add(k)

res2 = 0
for j in checked_nums:
    res2 += int(j)
print(f'Part 2: {res2}')
