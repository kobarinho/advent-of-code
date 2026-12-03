from pathlib import Path
import re

input_content = Path('./day_1_input.txt').read_text().split('\n')
pattern = r"(?=([1-9]|one|two|three|four|five|six|eight|seven|nine))"

NUMBER_DICT = {
    'one':'1',
    'two':'2',
    'three':'3',
    'four':'4',
    'five':'5',
    'six':'6',
    'eight':'8',
    'seven':'7',
    'nine':'9'
}

sum = 0
for line in input_content:
    number_list = re.findall(pattern, line)
    
    if number_list:
        first_candidate, last_candidate = number_list[0], number_list[-1]
        first_number, last_number = NUMBER_DICT.get(first_candidate, first_candidate), NUMBER_DICT.get(last_candidate, last_candidate)
        sum += int(first_number + last_number)

if __name__ == '__main__':
    print(sum)




