from collections import Counter


def part_a(input: list[str]) -> int:
    top_3 = Counter([int(x) for x in input]).most_common(3)

    top_3_elements = [item for item, _ in top_3]

    product = 1
    for item in top_3_elements:
        product *= item

    return product


def part_b(input: list[str]) -> int:
    min_3 = Counter([int(x) for x in input]).most_common()[:-4:-1]

    min_3_elements = [item for item, _ in min_3]

    product = 1
    for item in min_3_elements:
        product *= item

    return product


if __name__ == "__main__":
    with open(__file__.replace("run.py", "input.txt"), "r") as f:
        input = f.read().split("\n")

    print(f"part_a: {part_a(input)}")
    print(f"part_b: {part_b(input)}")
