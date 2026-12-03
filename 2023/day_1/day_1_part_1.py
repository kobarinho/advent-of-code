from pathlib import Path

input_content = Path('./day_1_input.txt').read_text().split('\n')

sum = 0

for line in input_content:
    number_list = [x for x in line if x.isnumeric()]
    if number_list:
        first_number, last_number = number_list[0], number_list[-1]
        sum += int(first_number + last_number)

if __name__ == '__main__':
    print(sum)