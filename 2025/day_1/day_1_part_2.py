from pathlib import Path
import re

input_content = Path('./day_1_input.txt').read_text()
pattern = r"([RL][0-9]+)\n"
instruction_list = re.findall(pattern, input_content)

position = 50
zero_counter = 0

for instruction in instruction_list:
    direction, magnitude = 2 * (instruction[0] == 'R') - 1, int(instruction[1:])
    position = (position * direction) % 100
    new_position = position + magnitude
    zero_counter, position = zero_counter + abs(new_position // 100), (new_position * direction) % 100
if __name__ == '__main__':
    print(zero_counter)