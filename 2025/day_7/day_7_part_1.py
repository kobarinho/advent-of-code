from pathlib import Path

main_matrix = [list(line) for line in Path('./day_7_input.txt').read_text().split('\n')]

total_splits = 0

for line_index, line in enumerate(main_matrix[1:]):
    line_index += 1
    for char_index, char in enumerate(line):
        if main_matrix[line_index - 1][char_index] in ['|', 'S']:
            match char:
                case '.':
                    main_matrix[line_index][char_index] = '|'
                case '^':
                    main_matrix[line_index][char_index + 1] = main_matrix[line_index][char_index - 1] = '|'
                    total_splits += 1
                case _:
                    pass 

if __name__ == '__main__':
    for line in main_matrix:
        print(''.join(line))
    print(total_splits)