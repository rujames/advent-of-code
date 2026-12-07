import re
from dataclasses import dataclass
from typing import ClassVar


@dataclass
class AbsoluteReference:
    pattern: ClassVar[str] = r"([A-Z]+) is at (\d+),(\d+)"
    x: int
    y: int

    @staticmethod
    def from_match(m: re.Match) -> "AbsoluteReference":
        return AbsoluteReference(
            x=int(m.group(2)),
            y=int(m.group(3)),
        )


@dataclass
class RelativeReference:
    pattern: ClassVar[str] = r"([A-Z]+) is ([-+]\d+),([-+]\d+) from ([A-Z]+)"
    location: str
    dx: int
    dy: int

    @staticmethod
    def from_match(m: re.Match) -> "RelativeReference":
        return RelativeReference(
            location=m.group(4),
            dx=int(m.group(2)),
            dy=int(m.group(3)),
        )


@dataclass
class BetweenReference:
    pattern: ClassVar[str] = r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)"
    start: str
    end: str

    @staticmethod
    def from_match(m: re.Match) -> "BetweenReference":
        return BetweenReference(
            start=m.group(2),
            end=m.group(3),
        )


@dataclass
class SkewerReference:
    centre: str
    opposite: str


Reference = AbsoluteReference | RelativeReference | BetweenReference

            
def parse(line: str) -> list[tuple[str, Reference]]:
    if m := re.search(AbsoluteReference.pattern, line):
        return [(m.group(1), AbsoluteReference.from_match(m))]
    if m := re.search(RelativeReference.pattern, line):
        principal = m.group(1), RelativeReference.from_match(m)
        inverse = principal[1].location, RelativeReference(
            location=principal[0],
            dx=-principal[1].dx,
            dy=-principal[1].dy
        )
        return [principal, inverse]
    if m := re.search(BetweenReference.pattern, line):
        principal = m.group(1), BetweenReference.from_match(m)
        start_skewer = principal[1].start, SkewerReference(
            centre=principal[0],
            opposite=principal[1].end,
        )
        end_skewer = principal[1].end, SkewerReference(
            centre=principal[0],
            opposite=principal[1].start,
        )
        return [principal, start_skewer, end_skewer]
    raise ValueError()


instructions = open("inputs/07.txt").read().splitlines()


def resolve(location: str, facts: dict[str, list[Reference]]) -> AbsoluteReference | None:
    references = facts.pop(location, [])
    if reference := next((r for r in references if isinstance(r, AbsoluteReference)), None):
        facts[location] = [reference]
        return reference
    for reference in references:
        if isinstance(reference, RelativeReference):
            if not (location_reference := resolve(reference.location, facts)):
                continue
            reference = AbsoluteReference(
                x=location_reference.x + reference.dx,
                y=location_reference.y + reference.dy,
            )
            facts[location] = [reference]
            return reference
        if isinstance(reference, BetweenReference):
            if not (start_reference := resolve(reference.start, facts)):
                continue
            if not (end_reference := resolve(reference.end, facts)):
                continue
            reference = AbsoluteReference(
                x=(start_reference.x + end_reference.x) // 2,
                y=(start_reference.y + end_reference.y) // 2,
            )
            facts[location] = [reference]
            return reference
        if isinstance(reference, SkewerReference):
            if not (centre_reference := resolve(reference.centre, facts)):
                continue
            if not (opposite_reference := resolve(reference.opposite, facts)):
                continue
            reference = AbsoluteReference(
                x=(opposite_reference.x + 2*(centre_reference.x - opposite_reference.x)),
                y=(opposite_reference.y + 2*(centre_reference.y - opposite_reference.y)),
            )
            facts[location] = [reference]
            return reference

    return None


def find(instructions: list[str], target: str) -> str:
    facts_ungrouped = [t for l in instructions for t in parse(l)]
    locations = { t[0] for t in facts_ungrouped }
    facts = { l: [t[1] for t in facts_ungrouped if t[0] == l] for l in locations }
    coords = resolve(target, facts)
    assert coords is not None
    return f"{coords.x},{coords.y}"


def part_one(instructions: list[str]) -> str:
    return find(instructions, "SHOVEL")


def part_two(instructions: list[str]) -> str:
    return find(instructions, "X")


print(part_one(instructions))
print(part_two(instructions))
