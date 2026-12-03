from pathlib import Path

input_content = Path('./day_3_input.txt').read_text().split('\n')
input_values = [list(line) for line in input_content]
class Grid : 
    def __init__(self, values: list[list[str]]) -> None:
        self.values : list[list[str]] = values 
        self.i_size : int = len(values)
        self.j_size : int = len(values[0])
    
    @staticmethod
    def is_symbol(char: str) -> bool:
        return not(char.isnumeric() or char == '.')
    
    def is_symbol_adjacent(self, i: int, j: int) -> bool:
        is_symbol_adjacent = False
        for i_step in [-1, 0, 1]:
            for j_step in [-1, 0, 1]:
                neighbour_i, neighbour_j = i + i_step, j + j_step
                if neighbour_i in range(self.i_size) and neighbour_j in range(self.j_size):
                    is_symbol_adjacent = is_symbol_adjacent or self.is_symbol(self.values[neighbour_i][neighbour_j])
        return is_symbol_adjacent
    
    def get_part_numbers_sum(self : 'Grid') -> int:
        sum = 0
        for i, line in enumerate(self.values):
            number_in_progress = 0
            is_symbol_adjacent = False
            for j, char in enumerate(line):
                #print(char)
                if char.isnumeric():
                    number_in_progress = int(str(number_in_progress) + char)
                    is_symbol_adjacent = is_symbol_adjacent or self.is_symbol_adjacent(i,j)
                    if j == self.j_size - 1:
                        sum += number_in_progress * is_symbol_adjacent
                else:
                    sum += number_in_progress * is_symbol_adjacent
                    number_in_progress = 0
                    is_symbol_adjacent = False
                
        return sum
        

if __name__ == '__main__':
    grid = Grid(input_values)
    print(grid.get_part_numbers_sum())

                    







                    


