from pathlib import Path
from math import prod

def get_distances_to_shelter (region: list[list[str]]) -> dict[tuple[int, int], int]:
    n, m = len(region), len(region[0])
    distance_dictionary = {(i,j) : 0 for i, i_line in enumerate(region) for j, symbol in enumerate(i_line) if symbol == "S"}
    bfs_queue = list(distance_dictionary)
    while bfs_queue:
        current = bfs_queue.pop()
        i, j = current
        potential_neighbors = [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
        for next in [(c_i, c_j) for c_i, c_j in potential_neighbors if (c_i in range(n) and c_j in range(m))]:
            n_i, n_j = next            
            if next not in distance_dictionary and region[n_i][n_j] in [".", "@"]:
                    distance_dictionary[next] = distance_dictionary[current] + 1
                    bfs_queue.append(next)
    return distance_dictionary

if __name__ == '__main__':
    contents = Path('day_10_input.txt').read_text().split("\n\n")
    region_list = [[list(line) for line in region.split("\n")] for region in contents]
    robot_coordinates_per_region = [[(i, j) for i, i_line in enumerate(region) for j, symbol in enumerate(i_line) if symbol == "@"] for region in region_list]
    total_distance_list = [sum([get_distances_to_shelter(region_list[region_index])[(i,j)] for (i, j) in robot_coordinates]) for region_index, robot_coordinates in enumerate(robot_coordinates_per_region)]
    print (prod(total_distance_list))    
