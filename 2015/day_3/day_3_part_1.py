from pathlib import Path

direction_list = Path('./day_3_input.txt').read_text()

x_pos, y_pos = 0, 0
x_dir, y_dir = 0, 0
houses_passed = {(x_pos, y_pos)}

def get_direction_coordinates(character : str) -> tuple[int]:
    match character:
        case '<':
            return (-1, 0)
        case '>':
            return (1, 0)
        case 'v':
            return (0, -1)
        case '^':
            return (0, 1)
        case _:
            return (0, 0)
        
for direction in direction_list:
    x_dir, y_dir = get_direction_coordinates(direction)
    x_pos += x_dir
    y_pos += y_dir
    houses_passed.add((x_pos, y_pos))

if __name__ == '__main__':
    print(len(houses_passed))