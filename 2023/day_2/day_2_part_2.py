from pathlib import Path
import re

input_content = Path('./day_2_input.txt').read_text().split('\n')

pattern = r": ((?:.)+)"
red_pattern = r"([0-9]+) red"
green_pattern = r"([0-9]+) green"
blue_pattern = r"([0-9]+) blue"

sum = 0

for line in input_content:
    match_string = re.findall(pattern, line)[0]
    set_list = match_string.split(';')
    max_red = max_green = max_blue = 0
    for s in set_list:
        red_match, green_match, blue_match = re.findall(red_pattern, s), re.findall(green_pattern, s), re.findall(blue_pattern, s)
        red = int(red_match[0]) if red_match else 0
        green = int(green_match[0]) if green_match else 0
        blue = int(blue_match[0]) if blue_match else 0
        max_red = max(red, max_red)
        max_green = max(green, max_green)
        max_blue = max(blue, max_blue)
    sum += max_red * max_green * max_blue     

if __name__ == '__main__':
    print(sum)