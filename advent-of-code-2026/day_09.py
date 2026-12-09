from itertools import accumulate, pairwise, repeat


grid = open("inputs/09.txt").read().splitlines()


def neighbours(indexed: dict[tuple[int,int], str], ij: tuple[int, int]) -> tuple[str, ...]:
    i, j = ij
    return tuple(indexed.get(k, "#") for k in [(i-1, j), (i, j+1), (i+1, j), (i, j-1)])


def infer(indexed: dict[tuple[int,int], str], ij: tuple[int, int]) -> str:
    if indexed[ij] != ".":
        return indexed[ij]
    above, right, below, left = neighbours(indexed, ij)
    connected_above, blocked_above = above in "F7|", above in "JL-#"
    connected_right, blocked_right = right in "J7-", right in "FL|#"
    connected_below, blocked_below = below in "JL|", below in "F7-#"
    connected_left, blocked_left = left in "FL-", left in "J7#|"
    if (connected_above and connected_below) or (blocked_left and blocked_right):
        return "|"
    if (connected_left and connected_right) or (blocked_above and blocked_below):
        return "-"
    if (connected_above and connected_right) or (blocked_below and blocked_left):
        return "L"
    if (connected_above and connected_left) or (blocked_below and blocked_right):
        return "J"
    if (connected_below and connected_right) or (blocked_above and blocked_left):
        return "F"
    if (connected_below and connected_left) or (blocked_above and blocked_right):
        return "7"
    return "."


base_scores = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}
def score(indexed: dict[tuple[int,int], str], ij: tuple[int, int]) -> int:
    base_score = base_scores.get(indexed[ij], 0)
    position_factor = 1 + ij[0] + 1000*ij[1]
    return base_score * position_factor


def part_one(grid: list[str]) -> int:
    indexed = {(i, j): c for i, r in enumerate(grid) for j, c in enumerate(r)}
    fixed = next(a for a, b in pairwise(accumulate(repeat(indexed), lambda agg, _: {ij: infer(agg, ij) for ij in agg})) if a == b)
    return sum(score(fixed, ij) for ij in fixed)


print(part_one(grid))
