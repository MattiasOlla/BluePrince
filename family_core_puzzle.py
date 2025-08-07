import itertools
import operator
from base64 import b64decode
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Literal, TypeAlias, TypeGuard

FourNumbers: TypeAlias = tuple[int, int, int, int]
Operator = Literal["-", "*", "/"]
OPERATIONS: dict[Operator, Callable[[float, float], float]] = {
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}

# Encode the note using base 64, to not spoil anything
WORDS = [
    line.split(" ")
    for line in b64decode(
        "UElHUyBTQU5EIE1BSUwgREFURSBIRUFECkNMQU0gUEVBSyBIRUFUIEpPWUEgV0VMTApUT0FEIENBUkQgV0lMTC"
        "BUQVBFIExFR1MKVFJFRSBST0FEIE1BSUQgU0xBQiBST0NLCkhBTkQgVkFTRSBTQUZFIENMQVkgVE9FUw=="
    )
    .decode("utf-8")
    .split("\n")
]


@dataclass
class CoreOption:
    numbers: FourNumbers
    operation_sequence: tuple[Operator, Operator, Operator]
    value: int = field(init=False, default=-1)
    is_valid: bool = field(init=False, default=False)

    def __post_init__(self):
        num1, num2, num3, num4 = self.numbers
        op1, op2, op3 = (OPERATIONS[op] for op in self.operation_sequence)
        intermediate1 = op1(num1, num2)
        intermediate2 = op2(intermediate1, num3)
        candidate = op3(intermediate2, num4)
        self.value = int(candidate)
        if (
            candidate > 0
            and is_int(candidate)
            # We apparently allow halves in the intermediate results, but not larger denominators
            and is_int(2 * intermediate1)
            and is_int(2 * intermediate2)
        ):
            self.is_valid = True

    def __str__(self) -> str:
        num1, num2, num3, num4 = self.numbers
        op1, op2, op3 = self.operation_sequence
        return f"+ {num1:>2} {op1} {num2:>2} {op2} {num3:>2} {op3} {num4:>2} = {self.value:>2}"


def is_int(num) -> TypeGuard[int]:
    return abs(int(num) - num) < 1e-3


def numeric_core(numbers: FourNumbers) -> CoreOption:
    core_options = (
        CoreOption(numbers=numbers, operation_sequence=ops)
        for ops in itertools.permutations(OPERATIONS.keys(), 3)
    )
    valid_options = (opt for opt in core_options if opt.is_valid)
    return min(valid_options, key=lambda opt: opt.value)


def word_to_numbers(word: str) -> FourNumbers:
    numbers = tuple(ord(c.upper()) - 64 for c in word)
    assert len(numbers) == 4
    return numbers


def number_to_char(number: int) -> str:
    return chr(number + 64)


def main():
    result = ""
    for line in WORDS:
        result += "\n"
        for word in line:
            core = numeric_core(word_to_numbers(word))
            letter = number_to_char(core.value)
            print(f"{word}: {core}  =>  {letter}")
            result += letter

    print(result)


if __name__ == "__main__":
    main()
