from itertools import accumulate, pairwise, repeat


grid = open("inputs/09.txt").read().splitlines()


def neighbours(indexed: dict[tuple[int, int], str], ij: tuple[int, int]) -> dict[tuple[int, int], str]:
    i, j = ij
    return {k: indexed.get(k, "#") for k in [(i-1, j), (i, j+1), (i+1, j), (i, j-1)]}


def possibilities_for(indexed: dict[tuple[int,int], str], ij: tuple[int, int]) -> set[str]:
    above, right, below, left = neighbours(indexed, ij).values()

    connected_above, blocked_above = above in "F7|", above in "JL-#"
    connected_right, blocked_right = right in "J7-", right in "FL|#"
    connected_below, blocked_below = below in "JL|", below in "F7-#"
    connected_left, blocked_left = left in "FL-", left in "J7|#"

    possibilities = set("|-FJL7")
    if connected_above:
        possibilities -= set("F7-")
    elif blocked_above:
        possibilities -= set("JL|")
    if connected_right:
        possibilities -= set("J7|")
    elif blocked_right:
        possibilities -= set("FL-")
    if connected_below:
        possibilities -= set("JL-")
    elif blocked_below:
        possibilities -= set("F7|")
    if connected_left:
        possibilities -= set("FL|")
    if blocked_left:
        possibilities -= set("J7-")

    return set(possibilities)


def infer(indexed: dict[tuple[int, int], str], ij: tuple[int, int]) -> str:
    if indexed[ij] != ".":
        return indexed[ij]
    possibilities = possibilities_for(indexed, ij)
    if len(possibilities) == 1:
        return "".join(possibilities)
    if len(possibilities) == 0:
        return "!"
    return "."


def fix(indexed: dict[tuple[int, int], str]) -> dict[tuple[int, int], str]:
    return next(a for a, b in pairwise(accumulate(repeat(indexed), lambda agg, _: {ij: infer(agg, ij) for ij in agg})) if a == b or "!" in a.values())


base_scores = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}
def score(indexed: dict[tuple[int, int], str], ij: tuple[int, int]) -> int:
    base_score = base_scores.get(indexed[ij], 0)
    position_factor = 1 + ij[0] + 1000*ij[1]
    return base_score * position_factor


def part_one(grid: list[str]) -> int:
    indexed = {(i, j): c for i, r in enumerate(grid) for j, c in enumerate(r)}
    fixed = fix(indexed)
    return sum(score(fixed, ij) for ij in indexed)


def connected_neighbours(indexed: dict[tuple[int, int], str], ij: tuple[int, int]) -> set[tuple[int, int]]:
    i, j = ij
    match indexed[ij]:
        case "|":
            return {(i+1, j), (i-1, j)}
        case "-":
            return {(i, j+1), (i, j-1)}
        case "F":
            return {(i+1, j), (i, j+1)}
        case "J":
            return {(i-1, j), (i, j-1)}
        case "L":
            return {(i-1, j), (i, j+1)}
        case "7":
            return {(i, j-1), (i+1, j)}
        case _:
            return set()


def loop_length_for(indexed: dict[tuple[int, int], str], ij: tuple[int, int]) -> int:
    if indexed[ij] not in "|-FJL7":
        return 0
    frontier = seen = {ij}
    while frontier:
       ns = [n for f in frontier for n in connected_neighbours(indexed, f)]
       if len(ns) < 2 * len(frontier):
            return 0
       frontier = set(ns) - seen
       seen = set(ns) | seen
    return len(seen)


def closes_early(indexed: dict[tuple[int, int], str], ij: tuple[int, int]) -> bool:
    expected_loop_length = len([ij for ij in indexed if indexed[ij] != "#"])
    return 0 < loop_length_for(indexed, ij) < expected_loop_length


def complete(
    indexed: dict[tuple[int, int], str],
    possibilities: dict[tuple[int, int], set[str]],
    frontier: set[tuple[int, int]]
) -> dict[tuple[int, int], str] | None:
    while frontier:
        ij = frontier.pop()
        p = "".join(possibilities.pop(ij))
        indexed[ij] = p
        if closes_early(indexed, ij):
            return None
        for n, v in neighbours(indexed, ij).items():
            if v != ".":
                continue
            possibilities[n] = possibilities_for(indexed, n)
            if not possibilities[n]:
                return None
            if len(possibilities[n]) == 1:
                frontier.add(n)
    if not possibilities:
        return indexed
    ij = min(possibilities, key=lambda k: len(possibilities[k]))
    for p in possibilities[ij]:
        if completed := complete(indexed.copy(), {**possibilities, ij: p}, {ij}):
            return completed


def part_two(grid: list[str]) -> int:
    indexed = {(i, j): c for i, r in enumerate(grid) for j, c in enumerate(r)}
    possibilities = {ij: possibilities_for(indexed, ij) for ij in indexed if indexed[ij] == "."}
    immediate = {ij for ij, ps in possibilities.items() if len(ps) == 1}
    assert (completed := complete(indexed, possibilities, immediate))
    return sum(score(completed, ij) for ij in indexed)


print(part_one(grid))
print(part_two(grid))
