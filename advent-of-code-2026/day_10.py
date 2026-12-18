from dataclasses import dataclass
from heapq import heapify, heappush, heappop
from math import inf, prod

@dataclass
class Region:
    crystals: set[tuple[int, int]]
    robots: tuple[tuple[int, int]]
    shelters: tuple[tuple[int, int]]
    distances: dict[tuple[int, int], int]

    @staticmethod
    def from_lines(lines: list[str]) -> "Region":
        crystals, robots, shelters = set(), [], []
        for i, line in enumerate(lines):
            for j, c in enumerate(line):
                match c:
                    case "#":
                        crystals.add((i, j))
                    case "@":
                        robots.append((i, j))
                    case "S":
                        shelters.append((i, j))
        return Region(
            crystals=crystals,
            robots=tuple(robots),
            shelters=tuple(shelters),
            distances={s: 0 for s in shelters},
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

    def _broadcast_neighbours(self, cells: tuple) -> set[tuple]:
        neighbours = set()
        for dx, dy in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
            neighbour_cell = []
            for (i, j) in cells:
                ij = (i+dx, j+dy)
                neighbour_cell.append(
                    ij if ij not in self.crystals else (i, j)
                )
            neighbours.add(tuple(neighbour_cell))
        return neighbours

    @property
    def minimum_instructions(self):
        self._fill_distances()
        return sum(self.distances[r] for r in self.robots)

    @property
    def minimum_broadcast(self):
        self._fill_distances()
        distances = {self.robots: 0}
        edge_priority = [(max(self.distances[r] for r in self.robots), self.robots)]
        heapify(edge_priority)
        while self.shelters not in distances:
            _, edge = heappop(edge_priority)
            next_edges = {n for n in self._broadcast_neighbours(edge) if distances.get(n, inf) > distances[edge] + 1}
            for next_edge in next_edges:
                distances[next_edge] = distances[edge] + 1
                heappush(edge_priority, (max(self.distances[c] for c in next_edge) + distances[next_edge], next_edge))
        return distances[self.shelters]

        
regions = [Region.from_lines(ls.split("\n")) for ls in open("inputs/10.txt").read().split("\n\n")]


def part_one(regions: list[Region]) -> int:
    return prod(r.minimum_instructions for r in regions)


def part_two(regions: list[Region]) -> int:
    return prod(r.minimum_broadcast for r in regions)


print(part_one(regions))
print(part_two(regions))
