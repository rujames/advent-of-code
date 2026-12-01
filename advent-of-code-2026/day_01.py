from collections import Counter
ids = [int(id) for id in open("inputs/01.txt").read().splitlines()]

def part_one(ids: list[int]) -> int:
    counts = Counter(ids)
    (a, _), (b, _), (c, _) = counts.most_common(3)
    return a * b * c

def part_two(ids: list[int]) -> int:
    counts = Counter(ids)
    (a, _), (b, _), (c, _) = counts.most_common()[:-4:-1]
    return a * b * c

print(part_one(ids))
print(part_two(ids))
