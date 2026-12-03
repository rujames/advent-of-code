from itertools import compress, count, islice, tee

trees = [[char == "#" for char in line] for line in open("inputs/03.txt").read().splitlines()]

def part_one(trees: list[list[bool]]):
    square_count = 0
    for base_i, line in enumerate(trees):
        for base_j in compress(count(), line):
            remaining_line = compress(
                count(base_j+1),
                islice(line, base_j+1, len(trees)-base_i+base_j),
            )
            remaining_distances = map(lambda j: j - base_j, remaining_line)
            square_count += sum(map(lambda d: trees[base_i+d][base_j] and trees[base_i+d][base_j+d], remaining_distances))
    return square_count

print(part_one(trees))
