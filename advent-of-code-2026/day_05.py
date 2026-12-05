import re
from itertools import accumulate, islice, pairwise, repeat

buttons = [m.group(1) for m in re.finditer(r"\[([^\]]*)\]", open("inputs/05.txt").read().strip())]

def press(display: str, button: str) -> str:
    next_display = display
    match button, list(button):
        case _, [digit]:
            next_display = display + digit if display != "0" else digit
        case _, ["*", digit]:
            next_display = str(int(display) * int(digit))
        case _, ["/", digit]:
            next_display = str(int(display) // int(digit))
        case _, [digit, "-", ">", replacement]:
            next_display = display.replace(digit, replacement)
        case "oct", _:
            next_display = oct(int(display))[2:]
        case "bksp", _:
            next_display = display[:-1] or "0"
    return next_display if len(next_display) < 5 else display

def part_one(buttons: list[str]) -> int:
    obtainable_within = accumulate(repeat({"0"}), lambda s, _: {press(d, b) for d in s for b in buttons})
    obtainable_within_3 = next(islice(obtainable_within, 3, None))
    return sum(int(display) for display in obtainable_within_3)

def part_two(buttons: list[str]) -> int:
    obtainable_within = accumulate(repeat({"0"}), lambda s, _: {press(d, b) for d in s for b in buttons})
    obtainable = next(a for a, b in pairwise(obtainable_within) if a == b)
    return sum(int(display) for display in obtainable)

print(part_one(buttons))
print(part_two(buttons))
