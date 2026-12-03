from pathlib import Path

def count_squares(grid : list[list[str]]) -> int:
    n, m = len(grid), len(grid[0])
    total_count = 0
    for i in range (n):
        for j in range (m):
            if grid[i][j] == '#':
                for p in range(1,min(n-i,m-j)):
                    total_count += (grid[i+p][j] == '#' and grid[i][j+p] == '#' and grid[i+p][j+p] == '#')
    return (total_count)

if __name__ == "__main__":
    main_grid = [list(line) for line in Path("day_03_input.txt").read_text().split("\n")]
    print(count_squares(main_grid))
    

