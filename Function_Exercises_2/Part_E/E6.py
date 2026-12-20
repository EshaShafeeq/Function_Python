

nums = [1, 2, 3, 4, 5, 6]

even = lambda x: x % 2 == 0

print(list(filter(even, nums)))   # [2, 4, 6]