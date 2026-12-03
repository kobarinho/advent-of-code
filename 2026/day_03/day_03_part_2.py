from pathlib import Path

def count_squares(grid : list[list[str]]) -> int:
    n, m = len(grid), len(grid[0])
    total_count = 0
    for i_pos in range (n):
        for j_pos in range (m):
            if grid[i_pos][j_pos] == '#':
                   for i_vec_diag in range(n - i_pos):
                        for j_vec_diag in range(1, m - j_pos):
                            i_pos_diag, j_pos_diag = i_pos + i_vec_diag, j_pos + j_vec_diag
                            if grid[i_pos_diag][j_pos_diag] == '#' and i_vec_diag % 2 == j_vec_diag % 2:
                                i_vec_cat, j_vec_cat = (i_vec_diag - j_vec_diag) // 2, (i_vec_diag + j_vec_diag) // 2
                                i_pos_cat_1, j_pos_cat_1 = i_pos + i_vec_cat, j_pos + j_vec_cat
                                i_pos_cat_2, j_pos_cat_2 = i_pos + j_vec_cat, j_pos - i_vec_cat
                                if i_pos_cat_1 in range(n) and j_pos_cat_1 in range(m) and i_pos_cat_2 in range(n) and j_pos_cat_2 in range(m):
                                    total_count += (grid[i_pos_cat_1][j_pos_cat_1] == '#' and grid[i_pos_cat_2][j_pos_cat_2] == '#')                        
    return (total_count)

if __name__ == "__main__":
    main_grid = [list(line) for line in Path("day_03_input.txt").read_text().split("\n")]
    print(count_squares(main_grid))
    

