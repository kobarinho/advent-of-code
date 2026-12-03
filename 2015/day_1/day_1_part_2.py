from pathlib import Path

current_floor = 0
counter = 0
for symbol in Path('./day_1_input.txt').read_text():
    current_floor += 2 * (symbol == '(') - 1
    counter += 1
    if current_floor < 0:
        break

if __name__ == '__main__':
    print(counter)