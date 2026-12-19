import re
from dataclasses import dataclass
from functools import reduce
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
        if self.operation == "-":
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


instructions = [Instruction.from_str(l) for l in open("inputs/11.txt").read().splitlines()]


def part_one(instructions: list[Instruction]) -> int:
    return reduce(lambda acc, inst: inst.apply(acc), instructions, 2026)


print(part_one(instructions))
