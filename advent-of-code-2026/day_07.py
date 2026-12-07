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


Reference = AbsoluteReference | RelativeReference | BetweenReference

            
def parse(line: str) -> tuple[str, Reference]:
    for reference_type in [AbsoluteReference, RelativeReference, BetweenReference]:
        if m := re.search(reference_type.pattern, line):
            return (m.group(1), reference_type.from_match(m))
    raise ValueError()


instructions = open("inputs/07.txt").read().splitlines()


def resolve(location: str, facts: dict[str, Reference]) -> AbsoluteReference:
    reference = facts[location]
    if isinstance(reference, AbsoluteReference):
        return reference
    if isinstance(reference, RelativeReference):
        location_reference = facts[reference.location]
        if not isinstance(location_reference, AbsoluteReference):
            location_reference = resolve(reference.location, facts)
        reference = facts[location] = AbsoluteReference(
            x=location_reference.x + reference.dx,
            y=location_reference.y + reference.dy,
        )
        return reference
    if isinstance(reference, BetweenReference):
        start_reference = facts[reference.start]
        if not isinstance(start_reference, AbsoluteReference):
            start_reference = resolve(reference.start, facts)
        end_reference = facts[reference.end]
        if not isinstance(end_reference, AbsoluteReference):
            end_reference = resolve(reference.end, facts)
        reference = facts[location] = AbsoluteReference(
            x=(start_reference.x + end_reference.x) // 2,
            y=(start_reference.y + end_reference.y) // 2,
        )
        return reference
    raise ValueError()


def part_one(instructions: list[str]) -> str:
    facts = dict(parse(l) for l in instructions)
    shovel = resolve("SHOVEL", facts)
    return f"{shovel.x},{shovel.y}"

print(part_one(instructions))
