from collections import Counter
import heapq, math

with open("./inputs/01.txt", 'r') as fp:
    count = Counter([int(line) for line in fp.readlines()])
    print(f"Part 1: {math.prod(n[0] for n in count.most_common(3))}")
    print(f"Part 2: {math.prod(heapq.nsmallest(3, count, key=count.get))}")

