from collections import Counter
from pathlib import Path
from math import prod

if __name__ == "__main__":
    print(prod([int(i) for i,_ in Counter(Path("day_01_input.txt").read_text().split("\n")).most_common()[::-1]][:3]))
