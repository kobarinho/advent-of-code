from pathlib import Path

input_content = Path('./day_3_input.txt').read_text().split('\n')
input_values = [list(line) for line in input_content]
class Grid : 
    def __init__(self : 'Grid', values: list[list[str]]) -> None:
        self.values : list[list[str]] = values 
        self.i_size : int = len(values)
        self.j_size : int = len(values[0])
    
    @staticmethod
    def is_symbol(char: str) -> bool:
        return not(char.isnumeric() or char == '.')
    
    def get_asterisk_adjacent(self : 'Grid', i: int, j: int) -> set[tuple[int, int]]:
        asterisk_set = set()
        for i_step in [-1, 0, 1]:
            for j_step in [-1, 0, 1]:
                neighbour_i, neighbour_j = i + i_step, j + j_step
                if neighbour_i in range(self.i_size) and neighbour_j in range(self.j_size) and self.values[neighbour_i][neighbour_j] == '*':
                    asterisk_set = {(neighbour_i, neighbour_j)}
        return asterisk_set
    
    def get_gear_sum(self : 'Grid') -> int:
        gear_sum = 0
        asterisk_dict : dict[tuple[int, int], list[int]] = {}
        for i, line in enumerate(self.values):
            number_in_progress = 0
            asterisk_set : set[tuple[int, int]] = set()
            for j, char in enumerate(line):
                if char.isnumeric():
                    number_in_progress = int(str(number_in_progress) + char)
                    asterisk_set.update(self.get_asterisk_adjacent(i, j))
                    if j == self.j_size - 1:
                        for asterisk in asterisk_set:
                            if asterisk_dict.get(asterisk, False):
                                asterisk_dict[asterisk].append(number_in_progress)
                            else:
                                asterisk_dict[asterisk] = [number_in_progress]
                else:
                    for asterisk in asterisk_set:
                        if asterisk_dict.get(asterisk, False):
                            asterisk_dict[asterisk].append(number_in_progress)
                        else:
                            asterisk_dict[asterisk] = [number_in_progress]
                    number_in_progress = 0
                    asterisk_set = set()                                       
        for asterisk in asterisk_dict:
            asterisk_numbers = asterisk_dict[asterisk]
            if len(asterisk_numbers) == 2:
                gear_sum += asterisk_numbers[-2] * asterisk_numbers[-1]
        return gear_sum

if __name__ == '__main__':
    grid = Grid(input_values)
    print(grid.get_gear_sum())