from pathlib import Path
DISTANCE_DICTIONNARY = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
}

def total_distance (program : str) -> int:
    current_letter = "r"
    distance_traveled = 0
    for instruction in program:
        distance_traveled += DISTANCE_DICTIONNARY[current_letter][instruction]
        current_letter = instruction
    return distance_traveled

if __name__ == "__main__":
    Program = Path("day_01_input.txt").read_text().strip()
    print(total_distance(Program))


    