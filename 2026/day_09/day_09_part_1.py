from pathlib import Path

PRINT_TIME_DICTIONNARY = {
    ".": 0,
    "#": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

TRACK_DICTIONNARY = {
    ("up", "right"): "L",
    ("right", "up"): "L",
    ("up", "down"): "|",
    ("down", "up"): "|",
    ("up", "left"): "J",
    ("left", "up"): "J",
    ("right", "down"): "F",
    ("down", "right"): "F",
    ("right", "left"): "-",
    ("left", "right"): "-",
    ("down", "left"): "7",
    ("left", "down"): "7"
}

NEIGHBOR_TRACK = {
    "up": (-1, 0, "7|F"),
    "right": (0, 1, "J-7"),
    "down": (1, 0, "J|L"),
    "left": (0, -1, "L-F")
}

def in_board (i: int, j: int, board: list[list[str]]) -> bool:
    n, m = len(board), len(board[0])
    return (i in range(n)) and (j in range(m))

def get_new_track (i: int, j: int, board: list[list[str]]) -> str:
    imposed_link = []
    link_option = []
    for direction, (di, dj, neighbors_pointing) in NEIGHBOR_TRACK.items():
        ni, nj = i + di, j + dj        
        if in_board(ni, nj, board):
            neighbor = board[ni][nj]
            if neighbor in neighbors_pointing:
                imposed_link.append(direction)
            elif neighbor == ".":
                link_option.append(direction)

    union_set = imposed_link + link_option

    if len(imposed_link) == 2:
        return TRACK_DICTIONNARY[tuple(imposed_link)]
    elif len(union_set) == 2:
        return TRACK_DICTIONNARY[tuple(union_set)]
    return "."

def get_final_track_matrix (board : list[list[str]]) -> None:
    potential_tracks = {(i, j) for i, i_line in enumerate(board) for j, symbol in enumerate(i_line) if symbol == "."}
    while potential_tracks:
        i, j = potential_tracks.pop()
        new_track = get_new_track(i, j, board)
        if new_track != ".":
            board[i][j] = new_track
            for di, dj, _ in NEIGHBOR_TRACK.values():
                ni, nj = i + di, j + dj
                if in_board(ni, nj, board) and board[ni][nj] == ".":
                    potential_tracks.add((ni, nj))

def get_print_time (board : list[list[str]]) -> int:
    return sum([PRINT_TIME_DICTIONNARY[track] * (1 + i + 1000*j) for i, i_line in enumerate(board) for j, track in enumerate(i_line)])

if __name__ == '__main__':
    contents = Path('day_09_input.txt').read_text().split("\n")
    main_board = [list(line) for line in contents]
    get_final_track_matrix(main_board)
    print(get_print_time(main_board))


    