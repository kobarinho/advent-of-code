from pathlib import Path
import re
import numpy as np

input_content = Path('./day_10_input.txt').read_text().split('\n')

light_diagram_pattern = r"\[([.#]+)\]"
buttons_pattern = r"\(([0-9,]+)\)"

light_diagram_list = [[int(x == '#') for x in re.findall(light_diagram_pattern, problem)[0]] for problem in input_content]

buttons_list = [[[int(x) for x in buttons.split(',')]for buttons in re.findall(buttons_pattern, problem)] for problem in input_content]

def get_joltage (partial_button_list : list[list[int]], lights_quantity: int) -> list[int]:
    return [[light for button in partial_button_list for light in button].count(light) for light in range(lights_quantity)]

def get_shorter_button_presses (buttons : list[list[int]], desired_joltage : list[int]):
    A_eq = np.transpose(np.array([[int(i in button) for i in range(len(desired_joltage))] for button in buttons]))
    b_eq = np.transpose(np.array(desired_joltage))
    
            
minimum_total_presses = 0

for index, light_diagram in enumerate(light_diagram_list):
    buttons = buttons_list[index]
    minimum_total_presses += get_shorter_button_presses(buttons, light_diagram)
    
if __name__ == '__main__':
    print(minimum_total_presses)

