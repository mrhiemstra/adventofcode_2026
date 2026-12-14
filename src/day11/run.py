import numpy as np
import numpy.typing as npt

def evaluate_conditions(instruction: str, acc: npt.NDArray[np.int64]) -> list[bool]:
    return [evaluate_condition(instruction, value) for value in acc]

def evaluate_condition(instruction: str, acc: int) -> bool:
    if 'if' not in instruction:
        return True
    
    instruction, condition = instruction.split(' if ')
    condition_val = int(condition.split(' ')[-1])

    if '>' in condition and not acc > condition_val:
        return False
    elif '<' in condition and not acc < condition_val:
        return False
    else:
        return True


def implement_instruction(instruction: str, acc: npt.NDArray[np.int64], reverse_direction: bool = False) -> npt.NDArray[np.int64]:
    expression = instruction.split(' = ')[-1]
    if expression.startswith('acc'):
        val = int(expression.split(' ')[2])
        acc = acc + val if not reverse_direction else acc - val
    else:
        val = int(expression.split(' - ')[-2])
        acc = val - acc

    return acc

def part_a(input: list[str]) -> int:
    acc = np.array([2026])
    for instruction in input:
        acc = implement_instruction(instruction, acc) if evaluate_condition(instruction, acc[0]) else acc
    
    return acc[0]


def part_b(input: list[str]) -> int:
    # replace by checking on intervals.
    acc = np.array([2026])

    for i_idx, instruction in enumerate(reversed(input)):
        print(f'At: {len(input) - i_idx}, len acc: {len(acc)}')

        acc_eval = implement_instruction(
            instruction, acc, reverse_direction=True
        )
    
        conditions = evaluate_conditions(instruction, acc_eval)
        if 'if' in instruction:
            executed = acc_eval[conditions]
            skipped = acc[~np.array(evaluate_conditions(instruction, acc))]
            acc = np.unique(np.concatenate((executed, skipped)))
        else:
            acc = acc_eval
            
    return len(acc)


if __name__ == "__main__":
    with open(__file__.replace("run.py", "input.txt"), "r") as f:
        input = f.read().split("\n")

    print(f"part_a: {part_a(input)}")
    print(f"part_b: {part_b(input)}")
