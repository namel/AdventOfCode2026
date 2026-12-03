from collections import defaultdict


with open('day1/input', 'r') as input:
    items = [int(l.strip()) for l in input.readlines()]
    items_dict = defaultdict(int)
    for i in items:
        items_dict[i] += 1
    sorted_items = sorted(items_dict.items(), key=lambda item_pair: item_pair[1], reverse=True)
    top3 = sorted_items[0:3]
    bottom3 = sorted_items[-3:]
    print(f'top3-multiplied = {top3[0][0]*top3[1][0]*top3[2][0]}')
    print(f'bottome3-multiplied = {bottom3[0][0]*bottom3[1][0]*bottom3[2][0]}')

