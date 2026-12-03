from itertools import chain, compress, count, islice, product

trees = [[char == "#" for char in line] for line in open("inputs/03.txt").read().splitlines()]

def part_one(trees: list[list[bool]]):
    square_count = 0
    for base_i, line in enumerate(trees):
        for base_j in compress(count(), line):
            remaining_trees = compress(
                count(base_j+1),
                islice(line, base_j+1, len(trees)-base_i+base_j),
            )
            remaining_distances = map(lambda j: j - base_j, remaining_trees)
            square_count += sum(map(lambda d: trees[base_i+d][base_j] and trees[base_i+d][base_j+d], remaining_distances))
    return square_count

def part_two(trees: list[list[bool]]):
    square_count = 0
    for base_i, line in enumerate(trees):
        for base_j in compress(count(), line):
            for di, remaining_line in enumerate(trees[base_i:base_i+base_j+1]):
                remaining_trees = compress(
                    count(base_j+1),
                    islice(remaining_line, base_j+1, len(trees)-base_i+base_j-di)
                )
                remaining_djs = map(lambda j: j - base_j, remaining_trees)
                square_count += sum(map(lambda dj: trees[base_i+dj][base_j-di] and trees[base_i+di+dj][base_j+dj-di], remaining_djs))
    return square_count

print(part_one(trees))
print(part_two(trees))
