from pathlib import Path
import re
input_content = Path('./day_6_input.txt').read_text().split('\n')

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
operation = ''
number_list = []
for index, operation_candidate in enumerate(input_content[-1]):
    column = [line[index] for line in input_content]
    if column == [' ' for _ in input_content]:
        total += get_result(number_list, operation)
        operation = ''
        number_list = []
    else:
        number_list.append(int(''.join(column[:-1])))
        if operation_candidate != ' ':
            operation = operation_candidate
if __name__ == '__main__':
    print(total)

