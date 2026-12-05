from collections import deque
from itertools import product


def mutate_number_by_button(number: int, button: str) -> int:
    b = button.removeprefix("[").removesuffix("]")
    match b:
        case "bksp":
            return number // 10
        case "oct":
            return int(format(number, "o"))
        case s if s.startswith("*"):
            m = int(s[1::])
            return number * m
        case s if s.startswith("/"):
            d = int(s[1::])
            return number // d
        case s if "->" in s:
            a, b = map(int, s.split("->"))
            return int(str(number).replace(str(a), str(b)))
        case _:  # Handles just a number being pressed
            a = int(s)
            if number == 0:
                return a

            return int(f"{number}{a}")


def try_combinations(buttons: list[str], unique_numbers: set[int]) -> set[int]:
    current_number = 0

    for button in buttons:
        current_number = mutate_number_by_button(current_number, button)
        unique_numbers.add(current_number)

    return unique_numbers


def part_a(input: list[str]) -> int:
    buttons = "".join(input).split(" ")
    unique_numbers: set[int] = set()

    for combination in product(buttons, repeat=3):
        unique_numbers = try_combinations(list(combination), unique_numbers)

    return sum(unique_numbers)


def part_b(input: list[str]) -> int:
    buttons = "".join(input).split(" ")

    unique_numbers = {0}
    queue = deque([0])

    while queue:
        current_number = queue.popleft()

        for button in buttons:
            new_number = mutate_number_by_button(current_number, button)

            if new_number > 9999:
                new_number = current_number

            if new_number not in unique_numbers:
                unique_numbers.add(new_number)
                queue.append(new_number)

    return sum(unique_numbers)


if __name__ == "__main__":
    with open(__file__.replace("run.py", "input.txt"), "r") as f:
        input = f.read().split("\n")

    print(f"part_a: {part_a(input)}")
    print(f"part_b: {part_b(input)}")
