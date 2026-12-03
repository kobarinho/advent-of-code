from pathlib import Path
import re

input_content = Path('./day_5_input.txt').read_text()
pattern = r":\n? ?((?:[0-9 \n])+)\n\n"
seeds_string, *maps_strings_list = re.findall(pattern, input_content)

seeds_list = [int(num) for num in seeds_string.split(' ')]
maps_list = [[tuple([int(num) for num in line.split(' ')]) for line in map_string.split('\n')] for map_string in maps_strings_list]
maps_number = len(maps_list)

def get_correspondance (source_to_destination_map : list[tuple[int, int, int]], source_number : int) -> int:
    for destination_range_start, source_range_start, range_length in source_to_destination_map:
        difference_to_source_range_start : int = source_number - source_range_start
        if difference_to_source_range_start in range(range_length):
            return destination_range_start + difference_to_source_range_start
    return source_number

source_list = seeds_list.copy()

for map in maps_list:
    destination_list = [get_correspondance(map, num) for num in source_list]
    source_list = destination_list.copy()

if __name__ == '__main__':
    print(min(source_list))
