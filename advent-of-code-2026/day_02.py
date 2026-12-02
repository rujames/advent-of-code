from itertools import count, cycle, dropwhile, islice

program = open("inputs/02.txt").read().strip()
initial_weights = "oygbvr"

def rotate(x: str, n: int) -> str:
    return x[n:] + x[:n]

def program_distance(program: str) -> int:
    distance = 0
    weights = initial_weights
    for char in program:
        step = weights.index(char) + 1
        distance += step
        weights = rotate(weights, step)
    return distance

def part_one(program: str) -> int:
    return program_distance(program)

def part_two(program: str) -> int:
    optimal_program = "".join(reversed(sorted(program, key=initial_weights.index)))
    return program_distance(optimal_program)

print(part_one(program))
print(part_two(program))

# Bonus: modelling the waypoint sequence as an infinite iterator

def part_one_alt(program: str) -> int:
    waypoints = zip(cycle("roygbv"), count())
    _, distance = next(waypoints)
    for char in program:
        _, distance = next(filter(lambda w: w[0] == char, waypoints))
    return distance

print(part_one_alt(program))
