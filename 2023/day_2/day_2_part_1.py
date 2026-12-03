from pathlib import Path
import re

input_content = Path('./day_2_input.txt').read_text().split('\n')

pattern = r": ((?:.)+)"
red_pattern = r"([0-9]+) red"
green_pattern = r"([0-9]+) green"
blue_pattern = r"([0-9]+) blue"

RED_MAX = 12
GREEN_MAX = 13
BLUE_MAX = 14

sum = 0

for line_index, line in enumerate(input_content):
    match_string = re.findall(pattern, line)[0]
    set_list = match_string.split(';')
    is_possible = True
    for s in set_list:
        red_match, green_match, blue_match = re.findall(red_pattern, s), re.findall(green_pattern, s), re.findall(blue_pattern, s)
        red = int(red_match[0]) if red_match else 0
        green = int(green_match[0]) if green_match else 0
        blue = int(blue_match[0]) if blue_match else 0
        is_possible = is_possible and (red <= RED_MAX) and (green <= GREEN_MAX) and (blue <= BLUE_MAX)

    sum += (line_index + 1) * is_possible

if __name__ == '__main__':
    print(sum)

        
    