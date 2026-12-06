import heapq
from collections import Counter

lines = open("day1.txt").readlines()
nums = [int(i.strip()) for i in lines]

numsDict = dict(Counter(nums))

max_heap = [(-val, key) for key, val in numsDict.items()]
min_heap = [(val, key) for key, val in numsDict.items()]

heapq.heapify(max_heap)
heapq.heapify(min_heap)

res1 = 1
res2 = 1

for i in range(3):
    value, key = heapq.heappop(max_heap)
    res1 = res1 * key
    value, key = heapq.heappop(min_heap)
    res2 = res2 * key

print(f"Part 1: {res1}")
print(f"Part 2: {res2}")
