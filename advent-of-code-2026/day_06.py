from itertools import accumulate, islice, pairwise, repeat

def parse_links(entry: str) -> set[frozenset[str]]:
    [x, ys] = entry.split("-")
    return {frozenset({x, y}) for y in ys.split(",")}

manual = {link for entry in open("inputs/06.txt").read().splitlines() for link in parse_links(entry)}

def edges(links: set[frozenset[str]]) -> set[str]:
    ids = {id for link in links for id in link}
    links_by_id = {id: {link for link in links if id in link} for id in ids}
    return {id for id, links in links_by_id.items() if len(links) < 5}

def excise(links: set[frozenset[str]], ids: set[str]) -> set[frozenset[str]]:
    return {link for link in links if not link & ids}

def part_one(manual: set[frozenset[str]]) -> str:
    links = manual | {frozenset({id}) for link in manual for id in link}
    layers = islice(accumulate(repeat(links), lambda s, _: excise(s, edges(s))), 1000)
    [[deepest]] = next(a for a, b in pairwise(layers) if not b)
    return deepest

print(part_one(manual))
