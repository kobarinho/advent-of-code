from pathlib import Path
import re

input_content = Path('./day_4_input.txt').read_text().split('\n')
input_values = [list(line) for line in input_content]

class Grid : 
    def __init__(self, values: list[list[str]]) -> None:
        self.values : list[list[str]] = values 
        self.i_size : int = len(values)
        self.j_size : int = len(values[0])

    def __str__(self):
        return ('\n'.join([''.join(line) for line in self.values]))
    
    def copy_grid (self : 'Grid', other : 'Grid') -> None:
        self.values = other.values
    
    def update_value (self : 'Grid', i : int, j : int, value : str) -> None:
        self.values[i][j] = value 

    def count_neighbouring_rolls (self : 'Grid', i : int, j : int) -> int:
        total_count = 0
        for i_step in [-1, 0, 1]:
            for j_step in [-1, 0, 1]:
                new_i, new_j = i + i_step, j + j_step
                if new_i in range(self.i_size) and new_j in range(self.j_size) and (i_step, j_step) != (0, 0):
                    total_count += self.values[new_i][new_j] == '@'
        return total_count
    
    def is_accessible_roll(self : 'Grid', i : int, j : int) -> bool:
        return self.values[i][j] == '@' and self.count_neighbouring_rolls(i, j) < 4
       
    def remove_accessible_rolls(self : 'Grid') -> int:
        aux_grid = Grid(self.values)
        total_removed = 0
        previously_removed = -1
        while previously_removed:
            previously_removed = 0
            for i in range(self.i_size):
                for j in range(self.j_size):
                    if self.is_accessible_roll(i, j):
                        aux_grid.update_value(i, j, '.')
                        previously_removed += 1
            self.copy_grid(aux_grid)
            total_removed += previously_removed
        return total_removed

if __name__ == '__main__':
    grid = Grid(input_values)
    grid.remove_accessible_rolls()
    print(grid)
    
