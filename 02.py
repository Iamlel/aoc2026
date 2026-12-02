from collections import Counter

ORDER = "roygbv"
order_dict = {color: index for index, color in enumerate(ORDER)}

with open("./inputs/02.txt", 'r') as fp:
    start = 0 
    total = 0
    line = fp.readline().strip()
    for ch in line:
        next_move = order_dict[ch]
        if (next_move - start == 0):
            total += len(ORDER)
        else:
            total += (next_move - start) % len(ORDER)
            start = next_move
    print(f"Part 1: {total}")

    count = Counter(line)
    print(f"Part 2: {count.total() * 6 - len(count.keys() & set(ORDER))}")
