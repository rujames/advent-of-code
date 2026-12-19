import re
from dataclasses import dataclass
from functools import reduce
from math import inf
from typing import Literal


@dataclass
class Action:
    operation: Literal["+", "-"]
    value: int

    @staticmethod
    def from_str(action: str) -> "Action":
        value = re.search(r"-?\d+", action).group()
        if "+" in action:
            return Action("+", int(value))
        else:
            return Action("-", int(value))

    def apply(self, acc: int) -> int:
        if self.operation == "+":
            return acc + self.value
        else:
            return self.value - acc

    def reverse(self, acc: int) -> int:
        if self.operation == "+":
            return acc - self.value
        else:
            return self.value - acc


@dataclass
class Condition:
    operation: Literal["<", ">"]
    value: int

    @staticmethod
    def from_str(cond: str) -> "Condition":
        operation, value = re.match(r"acc (<|>) (-?\d+)", cond).groups()
        return Condition(operation, int(value))

    def apply(self, acc: int) -> bool:
        if self.operation == "<":
            return acc < self.value
        else:
            return acc > self.value


@dataclass
class Instruction:
    action: Action
    condition: Condition | None

    @staticmethod
    def from_str(inst: str) -> "Instruction":
        action, _, cond = inst.partition(" if ")
        return Instruction(
            action=Action.from_str(action),
            condition=Condition.from_str(cond) if cond else None,
        )

    def apply(self, acc: int) -> int:
        if self.condition and not self.condition.apply(acc):
            return acc
        return self.action.apply(acc)

    def reverse(self, acc: int) -> set[int]:
        previous = set()
        changed = self.action.reverse(acc)
        if not self.condition or self.condition.apply(changed):
            previous.add(changed)
        if self.condition and not self.condition.apply(acc):
            previous.add(acc)
        return previous


instructions = [Instruction.from_str(l) for l in open("inputs/11.txt").read().splitlines()]


def part_one(instructions: list[Instruction]) -> int:
    return reduce(lambda acc, inst: inst.apply(acc), instructions, 2026)


@dataclass(frozen=True)
class Interval:
    start: int | float
    end: int | float

    def __add__(self, val: "Interval | int") -> "Interval":
        if isinstance(val, int):
            return Interval(self.start + val, self.end + val)
        else:
            return Interval(min(self.start, val.start), max(self.end, val.end))

    def __sub__(self, val: int) -> "Interval":
        return Interval(self.start - val, self.end - val)

    def __rsub__(self, val: int) -> "Interval":
        return Interval(val - self.end, val - self.start)

    def __mul__(self, interval: "Interval") -> "Interval | None":
        start = max(self.start, interval.start)
        end = min(self.end, interval.end)
        return Interval(start, end) if end >= start else None

    def __len__(self) -> int | float:
        return 1 + self.end - self.start

    def backtrace(self, inst: Instruction) -> set["Interval"]:
        action, condition = inst.action, inst.condition
        applied = self - action.value if action.operation == "+" else action.value - self
        if not condition:
            return {applied}
        elif condition.operation == "<":
            left = Interval(-inf, condition.value-1) * applied
            right = Interval(condition.value, inf) * self
            return {i for i in {left, right} if i}
        else:
            left = Interval(-inf, condition.value) * self
            right = Interval(condition.value+1, inf) * applied
            return {i for i in {left, right} if i}


def gather(intervals: set[Interval]) -> set[Interval]:
    ungathered = {i for i in intervals if i}
    gathered: set[Interval] = set()
    while ungathered:
        current = ungathered.pop()
        intersects = {i for i in gathered if (current - 1) * i or (current + 1) * i}
        gathered -= intersects
        gathered |= {sum(intersects, current)}
    return gathered
        

def part_two(instructions: list[Instruction]) -> int:
    intervals = {Interval(2026, 2026)}
    for instruction in reversed(instructions):
        intervals = gather({i for interval in intervals for i in interval.backtrace(instruction) if i})
    return sum(len(i) for i in intervals)


print(part_one(instructions))
print(part_two(instructions))
