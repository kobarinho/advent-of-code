from itertools import product
from pathlib import Path
from time import sleep

def append_A (value : str, A : str) -> str:
    if value == '0':
        return A
    return value + A

def mult_A (value : str, A: str) -> str:
    return str(int(value) * int(A))

def div_A (value : str, A: str) -> str:
    return str(int(value) // int(A))

def replace_A_B (value : str, A : str, B : str) -> str:
    return value.replace(A, B)

def oct_ (value : str) -> str:
    return oct(int(value))[2:]

def bksp_ (value : str) -> str:
    return value[:-1] if len(value) > 1 else "0"

def apply_instruction (value : str, instruction: str) -> str:
    if instruction == "[bksp]":
        return bksp_(value)
    if instruction == "[oct]":
        return oct_(value) 
    if "->" in instruction:
        A, B = instruction[1:-1].split("->")
        return replace_A_B(value, A, B)
    if "/" in instruction:
        return div_A(value, instruction[2:-1])
    if "*" in instruction:
        return mult_A(value, instruction[2:-1])
    return append_A(value, instruction[1:-1])

def execute_instructions (instruction_list : list[str]) -> str:
    result = "0"
    for instruction in instruction_list:
        result = apply_instruction(result, instruction)
    return result

def get_all_possible_values (button_list : list[str], max_presses : int) -> list[str]:
    total_values = set()
    for buttons_pressed in range(1, max_presses + 1):
        for permutation in product(button_list, repeat = buttons_pressed):
            result = execute_instructions(permutation)
            total_values.add(result)
    return total_values

if __name__ == "__main__":
    contents = Path("day_05_input.txt").read_text().strip()
    print(sum([int(i) for i in list(get_all_possible_values(contents.split(" "), 3))]))