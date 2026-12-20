import re
from dataclasses import dataclass
from functools import reduce
from math import inf
from typing import Literal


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

    def contains(self, val: int) -> bool:
        return self.start <= val <= self.end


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

    def image(self, interval: Interval) -> Interval:
        if self.operation == "+":
            return interval + self.value
        else:
            return self.value - interval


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

    def image(self, interval: Interval) -> set[Interval]:
        action, condition = self.action, self.condition
        if condition:
            intervals = set()
            applied_window = interval * (Interval(-inf, condition.value-1) if condition.operation == "<" else Interval(condition.value+1, inf))
            ignored_window = interval * (Interval(condition.value, inf) if condition.operation == "<" else Interval(-inf, condition.value))
            if applied_window is not None:
                intervals.add(action.image(applied_window))
            if ignored_window is not None:
                intervals.add(ignored_window)
            return intervals
        else:
            return {action.image(interval)}


instructions = [Instruction.from_str(l) for l in open("inputs/11.txt").read().splitlines()]


def part_one(instructions: list[Instruction]) -> int:
    return reduce(lambda acc, inst: inst.apply(acc), instructions, 2026)


def part_two(instructions: list[Instruction]) -> int:
    intervals = {Interval(-inf, inf)}
    for instruction in instructions:
        intervals = [j for i in intervals for j in instruction.image(i)]
    return sum(i.contains(2026) for i in intervals)
    

print(part_one(instructions))
print(part_two(instructions))
