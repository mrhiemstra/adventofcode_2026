def part_a(input: list[str]) -> int:
    square_count = 0

    for line_idx, line in enumerate(input):
        for char_start_idx, char in enumerate(line):
            if char != "#":
                continue

            for char_end_idx_raw, char_end in enumerate(line[char_start_idx + 1 :]):
                if char_end != "#":
                    continue
                char_end_idx = char_end_idx_raw + char_start_idx + 1
                distance = char_end_idx - char_start_idx

                if line_idx + distance >= len(input):
                    continue

                square_line = input[line_idx + distance]

                if (
                    square_line[char_start_idx] == "#"
                    and square_line[char_end_idx] == "#"
                ):
                    square_count += 1

    return square_count


def part_b(input: list[str]) -> int:
    square_count = 0

    for line_start_idx, line in enumerate(input):
        for char_start_idx, char in enumerate(line):
            if char != "#":
                continue

            for line_end_idx_raw, line_end in enumerate(input[line_start_idx + 1 :]):
                line_end_idx = line_end_idx_raw + line_start_idx + 1

                for char_end_idx, char_end in enumerate(line_end):
                    if char_end != "#":
                        continue

                    distance_lines = line_end_idx - line_start_idx
                    distance_chars = char_end_idx - char_start_idx

                    expected_reciprocal_start_line_idx = line_start_idx + distance_chars
                    expected_reciprocal_start_char_idx = char_start_idx - distance_lines
                    if (
                        expected_reciprocal_start_line_idx >= len(input)
                        or expected_reciprocal_start_line_idx < 0
                    ):
                        continue

                    if (
                        expected_reciprocal_start_char_idx
                        > len(input[expected_reciprocal_start_line_idx])
                        or expected_reciprocal_start_char_idx < 0
                    ):
                        continue

                    if expected_reciprocal_start_line_idx < line_start_idx:
                        continue

                    reciprocal_start_char = input[expected_reciprocal_start_line_idx][
                        expected_reciprocal_start_char_idx
                    ]

                    expected_reciprocal_stop_line_idx = (
                        expected_reciprocal_start_line_idx + distance_lines
                    )
                    expected_reciprocal_stop_char_idx = (
                        expected_reciprocal_start_char_idx + distance_chars
                    )
                    if (
                        expected_reciprocal_stop_line_idx >= len(input)
                        or expected_reciprocal_stop_line_idx < 0
                    ):
                        continue

                    if (
                        expected_reciprocal_stop_char_idx
                        > len(input[expected_reciprocal_stop_line_idx])
                        or expected_reciprocal_stop_char_idx < 0
                    ):
                        continue

                    reciprocal_stop_char = input[expected_reciprocal_stop_line_idx][
                        expected_reciprocal_stop_char_idx
                    ]

                    if expected_reciprocal_stop_line_idx < line_start_idx:
                        continue

                    if reciprocal_start_char == "#" and reciprocal_stop_char == "#":
                        square_count += 1

    return square_count


if __name__ == "__main__":
    with open(__file__.replace("run.py", "input.txt"), "r") as f:
        input = f.read().split("\n")

    print(f"part_a: {part_a(input)}")
    print(f"part_b: {part_b(input)}")
