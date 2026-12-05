def principal_period(s: str) -> str:
    n = len(s)

    for length in range(1, n + 1):
        # Try every possible alignment
        for offset in range(length):
            period = ["?"] * length
            valid = True

            for i, c in enumerate(s):
                if c == "?":
                    continue

                j = (i + offset) % length

                if period[j] == "?":
                    period[j] = c
                elif period[j] != c:
                    valid = False
                    break

            if valid:
                # Fill unknown positions with ? character
                return "".join(c for c in period)

    return ""


def part_a(input: list[str]) -> int:
    instruction_sum = 0

    for barcode in input:
        instruction = ""

        colors = [c for c in barcode if c != "?"]

        colors = list(set(colors))

        if len(colors) <= 1:
            # a = 'r' if len(colors) == 0 else colors[0]
            instruction = "?"
        else:
            instruction = principal_period(barcode)

        print(f"barcode: {barcode}, colors: {colors}, instruction: {instruction}")
        instruction_sum += len(instruction)

    return instruction_sum


def part_b(input: list[str]) -> int:
    merged_input = "".join(input)
    return len(principal_period(merged_input))


if __name__ == "__main__":
    with open(__file__.replace("run.py", "input.txt"), "r") as f:
        input = f.read().split("\n")

    print(f"part_a: {part_a(input)}")
    print(f"part_b: {part_b(input)}")
