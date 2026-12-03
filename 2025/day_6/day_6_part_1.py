from pathlib import Path
import re

input_content = Path('./day_6_input .txt').read_text().split('\n')
pattern = r"([0-9*+]+) {0,2}"
input_list = [re.findall(pattern, line) for line in input_content]

number_line_list = [[int(x) for x in line] for line in input_list[:-1]]
operation_list = input_list[-1]

def product (int_list : list[int]) -> int:
    match len(int_list):
        case 0:
            return 1
        case _:
            return int_list[0] * product(int_list[1:])
        
def get_result (number_list : list[int], operation: str) -> int:
    match operation:
        case '+':
            return sum(number_list)
        case '*':
            return product(number_list)
        case _:
            return 0

total = 0

for index, operation in enumerate(operation_list):
    total += get_result([number_line[index] for number_line in number_line_list], operation)

if __name__ == '__main__':
    print(total)