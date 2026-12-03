from pathlib import Path

main_matrix = [list(line) for line in Path('./day_7_input.txt').read_text().split('\n')]

for line_index, line in enumerate(main_matrix[1:]):
    line_index += 1
    for char_index, char in enumerate(line):
        up_char = main_matrix[line_index - 1][char_index]
        if up_char.isnumeric():
            match char:
                case '.':
                    main_matrix[line_index][char_index] = up_char
                case _ if char.isnumeric():
                    main_matrix[line_index][char_index] = str(int(char) + int(up_char))
                case '^':
                    left_char, right_char = main_matrix[line_index][char_index - 1], main_matrix[line_index][char_index + 1]
                    match left_char:
                        case '.':
                            main_matrix[line_index][char_index - 1] = up_char
                        case _:
                            main_matrix[line_index][char_index - 1] = str(int(left_char) + int(up_char))   
                    match right_char:
                        case '.':
                            main_matrix[line_index][char_index + 1] = up_char
                        case _:
                            main_matrix[line_index][char_index + 1] = str(int(right_char) + int(up_char))  
                case _:
                    pass

if __name__ == '__main__':
    print(sum([int(i) if i.isnumeric() else 0 for i in main_matrix[-1]]))
    