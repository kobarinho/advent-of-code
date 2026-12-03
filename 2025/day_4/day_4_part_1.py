from pathlib import Path
import re

input_content = Path('./day_4_input.txt').read_text().split('\n')
input_values = [list(line) for line in input_content]

class Grid : 
    def __init__(self, values: list[list[str]]) -> None:
        self.values : list[list[str]] = values 
        self.i_size : int = len(values)
        self.j_size : int = len(values[0])

    def count_neighbouring_rolls (self : 'Grid', i : int, j : int) -> int:
        total_count = 0
        for i_step in [-1, 0, 1]:
            for j_step in [-1, 0, 1]:
                new_i, new_j = i + i_step, j + j_step
                if new_i in range(self.i_size) and new_j in range(self.j_size) and (i_step, j_step) != (0, 0):
                    total_count += self.values[new_i][new_j] == '@'
        return total_count
    
    def get_accessible_rolls_count(self : 'Grid') -> int:
        total_count = 0
        for i in range(self.i_size):
            for j in range(self.j_size):
                total_count += (self.values[i][j] == '@' and self.count_neighbouring_rolls(i, j) < 4)
        return total_count
    
if __name__ == '__main__':
    grid = Grid(input_values)
    print(grid.get_accessible_rolls_count())