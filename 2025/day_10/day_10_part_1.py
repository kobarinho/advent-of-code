from pathlib import Path
import re
from itertools import combinations

input_content = Path('./day_10_input.txt').read_text().split('\n')

light_diagram_pattern = r"\[([.#]+)\]"
buttons_pattern = r"\(([0-9,]+)\)"

light_diagram_list = [[int(x == '#') for x in re.findall(light_diagram_pattern, problem)[0]] for problem in input_content]

buttons_list = [[[int(x) for x in buttons.split(',')]for buttons in re.findall(buttons_pattern, problem)] for problem in input_content]

def get_result (partial_button_list : list[list[int]], lights_quantity: int) -> list[int]:
    return [[light for button in partial_button_list for light in button].count(light) % 2 for light in range(lights_quantity)]

def get_shorter_button_presses (buttons : list[list[int]], light_diagram : list[int]):
    for size in range(1, len(buttons) + 1):
        for partial_button_list in combinations(buttons, size):
            if get_result(partial_button_list, len(light_diagram)) == light_diagram:
                return size
            
minimum_total_presses = 0

for index, light_diagram in enumerate(light_diagram_list):
    buttons = buttons_list[index]
    minimum_total_presses += get_shorter_button_presses(buttons, light_diagram)
    
if __name__ == '__main__':
    print(minimum_total_presses)

