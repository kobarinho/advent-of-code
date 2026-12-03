from pathlib import Path
import re

input_content = Path('./day_2_input.txt').read_text()
pattern = r"([0-9]+)-([0-9]+),"
range_list = [(int(id_range[0]), int(id_range[1])) for id_range in re.findall(pattern, input_content)]
invalid_sum = 0

def isInvalid (id : int) -> bool:
    invalidity_pattern = r"\b([0-9]+)\1+\b"
    return  re.findall(invalidity_pattern, str(id)) != []

for id_range in range_list:
    for id in range(id_range[0], id_range[1] + 1):
        invalid_sum += id * isInvalid(id)

if __name__ == '__main__':
    print(invalid_sum)
