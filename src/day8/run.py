from math import isqrt

def char_at(seed: str, pos: int) -> str:
    seed_len = len(seed)

    while pos >= seed_len:
        needed = pos + 1 - seed_len
        step = (isqrt(8 * needed + 1) - 1) // 2

        if step * (step + 1) // 2 < needed:
            step += 1

        block_start = seed_len + step * (step - 1) // 2
        offset = pos - block_start
        pos = 2 * step - 2 - offset

    return seed[pos]


def password(seed: str, start: int, stop: int) -> str:
    return ''.join(
        char_at(seed, pos)
        for pos in range(start, stop)
    )

def part_a(input: list[str]) -> str:
    seed = input[0].split(': ')[-1]
    start = int(input[1].split(': ')[-1]) - 1
    password_length = int(input[2].split(': ')[-1])
    password_stop = start + password_length

    return password(seed, start, password_stop)

def part_b(input: list[str]) -> str:
    seed = input[0].split(': ')[-1]
    start = int(input[1].split(': ')[-1]) - 1 + 100000000000000
    password_length = int(input[2].split(': ')[-1])
    password_stop = start + password_length

    return password(seed, start, password_stop)
if __name__ == "__main__":
    with open(__file__.replace("run.py", "input.txt"), "r") as f:
        input = f.read().split("\n")

    print(f"part_a: {part_a(input)}")
    print(f"part_b: {part_b(input)}")
