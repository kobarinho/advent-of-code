from pathlib import Path

def append_A (value : str, A : str) -> str:
    if value == '0':
        return A
    return value + A

def mult_A (value : str, A: str) -> str:
    return str(int(value) * int(A))

def div_A (value : str, A: str) -> str:
    return str(int(value) // int(A))

def replace_A_B (value : str, A : str, B : str) -> str:
    return str(int(value.replace(A, B)))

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

def get_adjacent_values (value : str, button_list : list[str]) -> list[str]:
    return [apply_instruction(value, instruction) for instruction in button_list]

def get_all_possible_values (button_list : list[str], max_display : int) -> set[str] :
    attainable_numbers = {"0"}
    bfs_queue = ["0"]
    while bfs_queue:
        vertex = bfs_queue.pop(0)
        for adjacent_value in get_adjacent_values(vertex, button_list):
            if len(adjacent_value) <= max_display and adjacent_value not in attainable_numbers:
                attainable_numbers.add(adjacent_value)
                bfs_queue.append(adjacent_value)
    return attainable_numbers

if __name__ == "__main__":
    contents = Path("day_05_input.txt").read_text().strip()
    print(sum([int(i) for i in list(get_all_possible_values(contents.split(" "), 4))]))

   