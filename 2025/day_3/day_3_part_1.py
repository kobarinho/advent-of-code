from pathlib import Path
import re

input_content = Path('./day_3_example.txt').read_text()
pattern = r"([0-9]+)\n"
bank_list = re.findall(pattern, input_content)

def get_max_joltage(bank : str) -> int:
    bank_aux = [int(char) for char in bank]
    first_digit = max(bank_aux[:-1])
    second_digit = max(bank_aux[bank_aux.index(first_digit) + 1:])
    return 10 * first_digit + second_digit

total_joltage = 0

for bank in bank_list:    
    total_joltage += get_max_joltage(bank)

if __name__ == '__main__':
    print(total_joltage)