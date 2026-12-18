from dataclasses import dataclass
from math import prod

@dataclass
class Region:
    crystals: set[tuple[int, int]]
    robots: set[tuple[int, int]]
    shelters: set[tuple[int, int]]
    distances: dict[tuple[int, int], int]

    @staticmethod
    def from_lines(lines: list[str]) -> "Region":
        crystals, robots, shelters = set(), set(), set()
        for i, line in enumerate(lines):
            for j, c in enumerate(line):
                match c:
                    case "#":
                        crystals.add((i, j))
                    case "@":
                        robots.add((i, j))
                    case "S":
                        shelters.add((i, j))
        return Region(
            crystals=crystals,
            robots=robots,
            shelters=shelters,
            distances={s: 0 for s in shelters}
        )

    def _available_neighbours(self, ij: tuple[int, int]) -> set[tuple[int, int]]:
        i, j = ij
        return {k for k in [(i-1, j), (i, j+1), (i+1, j), (i, j-1)] if k not in self.crystals}

    def _fill_distances(self, max_distance: int = 0):
        edges = {ij for ij, d in self.distances.items() if d == max_distance}
        next_edges = {n for e in edges for n in self._available_neighbours(e) if n not in self.distances.keys()}
        if not next_edges:
            return
        for n in next_edges:
            self.distances[n] = max_distance + 1
        self._fill_distances(max_distance + 1)

    @property
    def minimum_instructions(self):
        self._fill_distances()
        return sum(self.distances[r] for r in self.robots)

        
regions = [Region.from_lines(ls.split("\n")) for ls in open("inputs/10.txt").read().split("\n\n")]


def part_one(regions: list[Region]) -> int:
    return prod(r.minimum_instructions for r in regions)


print(part_one(regions))
