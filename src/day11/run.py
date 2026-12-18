
def parse_condition(instruction: str) -> tuple[str, int] | None:
    if ' if ' not in instruction:
        return None

    _, condition = instruction.split(' if ')
    _, operator, value = condition.split()

    return operator, int(value)


def implement_instruction(
    instruction: str,
    acc: list[tuple[int, int]],
    reverse_direction: bool = False
) -> list[tuple[int, int]]:

    expression = instruction.split(' = ')[-1].split(' if ')[0]

    result: list[tuple[int,int]] = []

    if expression.startswith('acc'):
        val = int(expression.split(' ')[2])

        for lo, hi in acc:
            if reverse_direction:
                result.append((lo - val, hi - val))
            else:
                result.append((lo + val, hi + val))

    else:
        val = int(expression.split(' - ')[0])
        
        for lo, hi in acc:
            result.append((val - hi, val - lo))

    return result


def intersect_condition(intervals: list[tuple[int, int]], condition: tuple[str, int] | None, satisfied: bool=True) -> list[tuple[int, int]]:
    if condition is None:
        return intervals

    operator, value = condition
    result: list[tuple[int,int]] = []

    if operator == '<':
        boundary = (
            (float('-inf'), value - 1)
            if satisfied else
            (value, float('inf'))
        )
    else:
        boundary = (
            (value + 1, float('inf'))
            if satisfied else
            (float('-inf'), value)
        )

    for lo, hi in intervals:
        new_lo = int(max(lo, boundary[0]))
        new_hi = int(min(hi, boundary[1]))

        if new_lo <= new_hi:
            result.append((new_lo, new_hi))

    return result

def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not intervals:
        return []

    intervals.sort()
    merged = [intervals[0]]

    for lo, hi in intervals[1:]:
        prev_lo, prev_hi = merged[-1]

        if lo <= prev_hi + 1:
            merged[-1] = (prev_lo, max(prev_hi, hi))
        else:
            merged.append((lo, hi))

    return merged


def part_a(input: list[str]) -> int:
    acc = 2026

    for instruction in input:
        condition = parse_condition(instruction)

        if condition is not None:
            operator, value = condition

            if operator == '<' and not acc < value:
                continue
            if operator == '>' and not acc > value:
                continue

        acc = implement_instruction(
            instruction, [(acc, acc)]
        )[0][0]

    return acc


def part_b(input: list[str]) -> int:
    acc = [(2026, 2026)]

    for i_idx, instruction in enumerate(reversed(input)):
        condition = parse_condition(instruction)

        acc_eval = implement_instruction(
            instruction, acc, reverse_direction=True
        )

        executed = intersect_condition(
            acc_eval, condition, satisfied=True
        )

        skipped = (
            intersect_condition(acc, condition, satisfied=False)
            if condition is not None
            else []
        )

        acc = merge_intervals(executed + skipped)
        print(f'At: {len(input) - i_idx}, len intervals: {len(acc)}')

    return sum(hi - lo + 1 for lo, hi in acc)


if __name__ == "__main__":
    with open(__file__.replace("run.py", "input.txt"), "r") as f:
        input = f.read().split("\n")

    print(f"part_a: {part_a(input)}")
    print(f"part_b: {part_b(input)}")
