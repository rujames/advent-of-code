from itertools import accumulate, count, pairwise, product, repeat

def parse_links(entry: str) -> set[frozenset[str]]:
    [x, ys] = entry.split("-")
    return {frozenset({x, y}) for y in ys.split(",")}

manual = {link for entry in open("inputs/06.txt").read().splitlines() for link in parse_links(entry)}

def border(links: set[frozenset[str]]) -> set[str]:
    ids = {id for link in links for id in link}
    links_by_id = {id: {link for link in links if id in link} for id in ids}
    return {id for id, links in links_by_id.items() if len(links) < 5}

def excise(links: set[frozenset[str]], ids: set[str]) -> set[frozenset[str]]:
    return {link for link in links if not link & ids}

def part_one(manual: set[frozenset[str]]) -> str:
    links = manual | {frozenset({id}) for link in manual for id in link}
    layers = accumulate(repeat(links), lambda s, _: excise(s, border(s)))
    [[deepest]] = next(a for a, b in pairwise(layers) if not b)
    return deepest

def grow(all_links: set[frozenset[str]], links: set[frozenset[str]]) -> set[frozenset[str]]:
    ids = {id for link in links for id in link}
    return {link for link in all_links if link & ids}

def distance(links: set[frozenset[str]], x: str, y: str) -> int:
    layers = accumulate(repeat({frozenset({x})}), lambda s, _: grow(links, s))
    terminals = {link for link in links if y in link}
    return next(depth for depth, layer in zip(count(), layers) if terminals & layer)

def trilaterate(points: list[tuple[int, int]], distances: list[int]) -> set[tuple[int, int]]:
    x_min, x_max = max(x - d for (x, _), d in zip(points, distances)), min(x + d for (x, _), d in zip(points, distances))
    y_min, y_max = max(y - d for (_, y), d in zip(points, distances)), min(y + d for (_, y), d in zip(points, distances))
    return {
        (x, y)
        for x, y in product(range(x_min, x_max+1), range(y_min, y_max+1))
        if all(abs(x - xi) + abs(y - yi) == d for (xi, yi), d in zip(points, distances))
    }

def part_two(manual: set[frozenset[str]]) -> str:
    coordinates = [(47, 30), (29, 59), (56, 35)]
    distances = [distance(manual, "2026", id) for id in "123"]

    candidates = trilaterate(coordinates, distances)
    frontier = {"2026"}
    for depth in count(1):
        frontier = {id for link in manual for id in link if link & frontier} - frontier
        for n in frontier:
            n_candidates = trilaterate(coordinates, [distance(manual, n, id) for id in "123"])
            candidates = { c for c in candidates if any(abs(c[0] - nc[0]) + abs(c[1] - nc[1]) == depth for nc in n_candidates) }
        if not frontier or len(candidates) <= 1:
            break

    return str(next(iter(candidates)))

print(part_one(manual))
print(part_two(manual))

