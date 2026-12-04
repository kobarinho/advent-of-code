from pathlib import Path

def find_minimum_instructions(barcode : str) -> int:
    instructions_length = 1
    barcode_length = len(barcode)
    while instructions_length < barcode_length:
        is_valid = True
        for index in range(instructions_length):
            instruction_set = {"?"}
            for i in range(index, barcode_length, instructions_length):
                instruction_set.add(barcode[i])
            if len(instruction_set) > 2:
                is_valid = False
                break
        if is_valid:
            return instructions_length
        instructions_length += 1
    return instructions_length

if __name__ == "__main__":
    contents = Path("day_04_input.txt").read_text().split("\n")
    print(sum([find_minimum_instructions(i) for i in contents]))