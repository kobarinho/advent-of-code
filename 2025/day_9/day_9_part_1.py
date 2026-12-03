from pathlib import Path

red_tile_list = [tuple([int(x) for x in line.split(',')]) for line in Path('./day_9_input.txt').read_text().split('\n')]

area_created_list = [(abs(x_i - x_j + 1) * abs(y_i - y_j + 1), i, j) for i, (x_i, y_i) in enumerate(red_tile_list) for j, (x_j, y_j) in enumerate(red_tile_list) if i < j]

if __name__ == '__main__':
    print(max(area_created_list, key = lambda x : x[0]))


