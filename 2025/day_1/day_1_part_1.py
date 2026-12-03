from pathlib import Path
import re

input_content = Path('./day_1_input.txt').read_text()
pattern = r"([RL][0-9]+)\n"
instruction_list = re.findall(pattern, input_content)

position = 50
zero_counter = 0

for instruction in instruction_list:
    direction, magnitude = instruction[0], int(instruction[1:])
    magnitude *= 2 * (direction == 'R') - 1
    position = (position + magnitude) % 100
    if not position:
        zero_counter += 1

if __name__ == '__main__':
    print(zero_counter)


    




