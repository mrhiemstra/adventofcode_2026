def part_a(input: list[str]) -> int:
    joined_input = "".join(input)
    distance = 0

    pointer_waypoint = "r"
    repeating_waypoints = "roygbv"

    for instruction in joined_input:
        instruction_index = repeating_waypoints.index(instruction)
        pointer_index = repeating_waypoints.index(pointer_waypoint)

        if instruction_index == pointer_index:
            distance += len(repeating_waypoints)

        elif instruction_index > pointer_index:
            distance += instruction_index - pointer_index

        elif instruction_index < pointer_index:
            distance += len(repeating_waypoints) - (pointer_index - instruction_index)

        pointer_waypoint = instruction

    return distance


def part_b(input: list[str]) -> int:
    joined_input = "".join(input)

    # assume to start at red
    improved_program: str = joined_input.count("r") * "r"

    waypoints = "roygbv"
    done_waypoints = "r"
    distance = 0
    most_attractive_waypoint = ""

    while len(done_waypoints) < len(waypoints):
        for waypoint in waypoints:
            if waypoint in done_waypoints:
                continue

            last_waypoint = done_waypoints[-1]

            most_attractive_waypoint = ""
            most_attractive_waypoint_len = 0

            pointer_index = waypoints.index(waypoint)

            instruction_index = waypoints.index(last_waypoint)

            if instruction_index > pointer_index:
                distance = len(waypoints) - (pointer_index - instruction_index)

            elif instruction_index < pointer_index:
                distance = pointer_index - instruction_index

            if distance > most_attractive_waypoint_len:
                most_attractive_waypoint_len = distance
                most_attractive_waypoint = waypoint

        improved_program += (
            f"{most_attractive_waypoint * joined_input.count(most_attractive_waypoint)}"
        )
        done_waypoints += most_attractive_waypoint

    return part_a([improved_program])


if __name__ == "__main__":
    with open(__file__.replace("run.py", "input.txt"), "r") as f:
        input = f.read().split("\n")

    print(f"part_a: {part_a(input)}")
    print(f"part_b: {part_b(input)}")
