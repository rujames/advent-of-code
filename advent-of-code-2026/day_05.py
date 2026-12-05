import re
from itertools import accumulate, islice, repeat

buttons = [m.group(1) for m in re.finditer(r"\[([^\]]*)\]", open("inputs/05.txt").read().strip())]

def press(display: str, button: str) -> str:
    match list(button):
        case [digit]:
            return display + digit if display != "0" else digit
        case ["*", digit]:
            return str(int(display) * int(digit))
        case ["/", digit]:
            return str(int(display) // int(digit))
        case [digit, "-", ">", replacement]:
            return display.replace(digit, replacement)
        case ["o", "c", "t"]:
            return oct(int(display))[2:]
        case ["b", "k", "s", "p"]:
            return display[:-1] or "0"

def part_one(buttons: list[str]) -> int:
    obtainable_within = accumulate(repeat({"0"}), lambda s, _: {press(d, b) for d in s for b in buttons})
    return sum(int(display) for display in next(islice(obtainable_within, 3, None)))
