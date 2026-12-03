from pathlib import Path

current_floor = 0
for symbol in Path('./day_1_input.txt').read_text():
    current_floor += 2 * (symbol == '(') - 1

if __name__ == '__main__':
    print(current_floor)

