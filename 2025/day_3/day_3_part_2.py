from pathlib import Path
import re

input_content = Path('./day_3_input.txt').read_text()
pattern = r"([0-9]+)\n"
bank_list = re.findall(pattern, input_content)

def get_max_joltage(bank : str, battery_quantity : int) -> int:
    bank_aux = [int(char) for char in bank]
    max_joltage = ''
    last_index = -1
    for index in range(battery_quantity - 1):
        bank_aux_truncated = bank_aux[last_index + 1 : index - battery_quantity + 1]
        index_digit = max(bank_aux_truncated)
        last_index += 1 + bank_aux_truncated.index(index_digit) 
        max_joltage = max_joltage + str(index_digit)
    max_joltage = max_joltage + str(max(bank_aux[last_index + 1 :]))
    return int(max_joltage)        

total_joltage = 0

for bank in bank_list:    
    max_joltage = get_max_joltage(bank, 12)
    print(bank, max_joltage)
    total_joltage += max_joltage

if __name__ == '__main__':
    print(total_joltage)