from pathlib import Path

direction_list = Path('./day_3_input.txt').read_text()

x_pos1 = y_pos1 = x_pos2 = y_pos2 = 0
x_dir1 = y_dir1 = x_dir2 = y_dir2 = 0
is_real = True
houses_passed = {(x_pos1, y_pos2)}

def get_direction_coordinates(character : str, switch : bool)  -> tuple[int]:
    match character:
        case '<':
            return (-1 * switch, 0, -1 * (not switch), 0)
        case '>':
            return (1 * switch, 0, 1 * (not switch), 0)
        case 'v':
            return (0, -1 * switch, 0, -1 * (not switch))
        case '^':
            return (0, 1 * switch, 0, 1 * (not switch))
        case _:
            return (0, 0, 0, 0)
        
for direction in direction_list:
    x_dir1, y_dir1, x_dir2, y_dir2 = get_direction_coordinates(direction, is_real)
    x_pos1 += x_dir1
    y_pos1 += y_dir1
    x_pos2 += x_dir2
    y_pos2 += y_dir2
    houses_passed.add((x_pos1, y_pos1))
    houses_passed.add((x_pos2, y_pos2))
    is_real = not is_real

if __name__ == '__main__':
    print(len(houses_passed))