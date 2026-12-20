from pathlib import Path

def change_potential_track (i: int, j: int, board: list[list[str]]):
    imposed_link = set()
    link_option = set()
    try:
        up_track = board[i - 1][j]
        if up_track in ["7", "|", "F"]:
            imposed_link.add("up")
        elif up_track == ".":
            link_option.add("up")
    except:
        pass
    try:
        down_track = board[i + 1][j]
        if down_track in ["J", "|", "L"]:
            imposed_link.add("down")
        elif down_track == ".":
            link_option.add("down")
    except:
        pass
    try:
        left_track = board[i][j - 1]
        if left_track in ["L", "-", "F"]:
            imposed_link.add("left")
        elif left_track == ".":
            link_option.add("left")
    except:
        pass
    try:
        right_track = board[i][j + 1]
        if right_track in ["J", "-", "7"]:
            imposed_link.add("right")
        elif right_track == ".":
            link_option.add("right")
    except:
        pass

    

def get_track_presence_matrix (board : list[list[str]]):
    has_changed = True
    while has_changed:
        potential_tracks = [(i, j) for i, i_line in enumerate(board) for j, symbol in enumerate(i_line) if symbol == '.']
        for i, j in potential_tracks:
            
            
            if 

            



if __name__ == '__main__':
    contents = Path('day_09_example.txt').read_text().split("\n")
    main_board = [list(line) for line in contents]
    print(main_board)

    