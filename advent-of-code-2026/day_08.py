from itertools import count
from math import floor, sqrt


seed, password_start, password_length = (s.split(": ")[1] for s in open("inputs/08.txt").read().splitlines())
password_start, password_length = int(password_start), int(password_length)


def expand(seed: str, length: int) -> str:
    chain = seed
    for n in count(0):
        if len(chain) >= length:
            return chain
        chain = f"{chain}{chain[n:2*n+1][::-1]}"
    return chain


def read_password(chain: str, password_start: int, password_length: int) -> str:
    return chain[password_start-1:password_start+password_length-1]


def part_one(seed: str, password_start: int, password_length: int) -> str:
    chain = expand(seed, password_start + password_length)
    return read_password(chain, password_start, password_length)


def spigot(seed: str, index: int) -> str:
    if index < len(seed):
        return seed[index]
    step = int((sqrt(1 + 8*(index - len(seed))) - 1) // 2)
    step_offset = index - (len(seed) + step*(step+1) // 2)
    return spigot(seed,  2*step - step_offset)


def part_two(seed: str, password_start: int, password_length: int) -> str:
    password_start += 100000000000000
    return "".join(spigot(seed, k-1) for k in range(password_start, password_start + password_length))


print(part_one(seed, password_start, password_length))
print(part_two(seed, password_start, password_length))

