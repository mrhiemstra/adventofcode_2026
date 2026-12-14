L,R,U,D = 0,1,2,3

combinations = {
    'lr': [L, R],
    'lu': [L, U],
    'ld': [L, D],
    'ru': [R, U],
    'rd': [R, D],
    'du': [D, U]
}
connects_to_combination = {
    'lr': '-',
    'lu': 'J',
    'ld': '7',
    'ru': 'L',
    'rd': 'F',
    'du': '|'
}
connects_to_center = {
    L: ['-','F','L','.'], 
    R: ['-','7','J','.'],
    U: ['|','F','7','.'],
    D: ['|','L','J','.'],
}

tile_connections = {
    '-': {L, R},
    '|': {U, D},
    'F': {R, D},
    '7': {L, D},
    'L': {R, U},
    'J': {L, U},
}

directions = [
    (0, -1),  # left
    (0, 1),   # right
    (-1, 0),  # up
    (1, 0),   # down
]

opposite = [R, L, D, U]

lut_time = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def relevant_context(mainboard: list[str], line_index: int, tile_index: int) -> list[str]:
    l = mainboard[line_index][tile_index - 1] if tile_index > 0 else '#'
    r = mainboard[line_index][tile_index + 1] if tile_index < len(mainboard[line_index]) - 1 else '#'
    u = mainboard[line_index - 1][tile_index] if line_index > 0 else '#'
    d = mainboard[line_index + 1][tile_index] if line_index < len(mainboard) - 1 else '#'
    return [l,r,u,d]

def possible_connections_in_context(context: list[str]) -> tuple[int,list[str],list[bool]]:


    nof_connections = 0
    connections: list[str] = []
    connects_to_a_damaged_trace: list[bool] = []
    for combination in combinations:
        first_connection_idx, second_connection_idx = combinations[combination]

        first_connection = context[first_connection_idx]
        second_connection = context[second_connection_idx]
        first_connects = first_connection in connects_to_center[first_connection_idx]
        second_connects = second_connection in connects_to_center[second_connection_idx]

        if first_connects and second_connects:
            connection = connects_to_combination[combination]
            connections.append(connection)
            nof_connections += 1
            connects_to_a_damaged_trace.append('.' in [first_connection, second_connection])

    return nof_connections, connections, connects_to_a_damaged_trace

def repair_traces(mainboard: list[str]) -> tuple[list[str], dict[tuple[int,int],list[str]]]:
    improved_mainboard = mainboard.copy()
    unknowns: dict[tuple[int,int],list[str]] = {}

    for line_idx, line in enumerate(improved_mainboard):
        for tile_idx, char in enumerate(line): 
            if char != '.':
                continue

            context = relevant_context(improved_mainboard, line_idx, tile_idx)

            # damaged_traces_in_context = context.count('.')
            # if damaged_traces_in_context > 2:
            #     continue

            nof_possible_connections, possible_tiles, connects_to_a_damaged_trace = possible_connections_in_context(context)

            if nof_possible_connections == 1:
                current_line = list(improved_mainboard[line_idx])
                current_line[tile_idx] = possible_tiles[0]
                improved_mainboard[line_idx] = ''.join(current_line)
            elif nof_possible_connections - sum(connects_to_a_damaged_trace) == 1:
                index = connects_to_a_damaged_trace.index(False)
                current_line = list(improved_mainboard[line_idx])
                current_line[tile_idx] = possible_tiles[index]
                improved_mainboard[line_idx] = ''.join(current_line)     
            else:
                unknowns[line_idx,tile_idx] = possible_tiles
                
    return improved_mainboard, unknowns

def print_time(mainboard: list[str]) -> int:


    time = 0

    for line_idx, line in enumerate(mainboard):
        for tile_idx, char in enumerate(line): 
            if char in lut_time:
                time += lut_time[char] * (1000 * tile_idx + line_idx + 1)

    return time

def part_a(input: list[str]) -> int:

    old_mainboard = ['']
    new_mainboard = input

    while new_mainboard != old_mainboard:
        old_mainboard = new_mainboard.copy()
        new_mainboard, _ = repair_traces(new_mainboard)
      

    return print_time(new_mainboard)

def part_b(input: list[str]) -> int:
    return 0

if __name__ == "__main__":
    with open(__file__.replace("run.py", "input.txt"), "r") as f:
        input = f.read().split("\n")

    print(f"part_a: {part_a(input)}")
    print(f"part_b: {part_b(input)}")
