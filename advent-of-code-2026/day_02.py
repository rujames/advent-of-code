def rotate(x: str, n: int) -> str:
    return x[n:] + x[:n]

program = open("inputs/02.txt").read().strip()

def part_one(program: str) -> int:
    weights = "oygbvr"
    distance = 0
    for char in program:
        step = weights.index(char) + 1
        distance += step
        weights = rotate(weights, step)
    return distance

print(part_one(program))
