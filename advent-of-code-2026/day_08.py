from itertools import count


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


print(part_one(seed, password_start, password_length))
