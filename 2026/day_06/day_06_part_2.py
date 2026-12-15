from pathlib import Path
import re
import numpy as np

def get_vertex_dict (vertex_list : list[tuple[int, set[int]]]) -> dict[int, set[int]]:
    vertex_dict = {}
    for id, adjacent_ids in vertex_list:
        vertex_dict.setdefault(id, set())
        for aux_id in adjacent_ids:
            vertex_dict.setdefault(aux_id, set())
            vertex_dict[id].add(aux_id)
            vertex_dict[aux_id].add(id)
    return vertex_dict

def bfs_distance (vertex_dict : dict[int, set[int]], start : int) -> dict[int, int]:
    distance_dictionary = {start : 0}
    bfs_queue = [start]
    while bfs_queue:
        current = bfs_queue.pop(0)
        for next in vertex_dict[current]:
            if next not in distance_dictionary:
                    distance_dictionary[next] = distance_dictionary[current] + 1
                    bfs_queue.append(next)
    return distance_dictionary

def get_coordinates (vertex_dict : dict[int, set[int]], coordinates_1 : tuple[int, int], coordinates_2 : tuple[int, int], coordinates_3 : tuple[int, int]) -> dict[int, tuple[int, int]]:
    corners = [id for id, adjacent_ids in vertex_dict.items() if len(adjacent_ids) == 2]
    
    corner_0_0 = corners[0]
    distance_dictionnary_0_0 = bfs_distance(vertex_dict, corner_0_0)
    
    corner_n_n = max (distance_dictionnary_0_0, key = lambda id: distance_dictionnary_0_0[id])
    n = distance_dictionnary_0_0[corner_n_n]//2

    corner_0_n = [corner for corner in corners if corner not in (corner_0_0, corner_n_n)] [0]  
    distance_dictionnary_0_n = bfs_distance(vertex_dict, corner_0_n)
    
    coordinates_dictionnary = {}
    for id in vertex_dict:
        distance_0_0, distance_0_n = distance_dictionnary_0_0[id], distance_dictionnary_0_n[id]
        coordinates_dictionnary[id] = ((distance_0_0 + distance_0_n - n)//2, (distance_0_0 - distance_0_n + n)//2) 
    
    old_v_1_2 = (coordinates_dictionnary[2][0] - coordinates_dictionnary[1][0],
                 coordinates_dictionnary[2][1] - coordinates_dictionnary[1][1])
    old_v_1_3 = (coordinates_dictionnary[3][0] - coordinates_dictionnary[1][0],
                 coordinates_dictionnary[3][1] - coordinates_dictionnary[1][1])
    
    old_vectors = np.transpose(np.array([old_v_1_2,
                                        old_v_1_3]))
    
    new_v_1_2 = coordinates_2[0] - coordinates_1[0], coordinates_2[1] - coordinates_1[1]
    new_v_1_3 = coordinates_3[0] - coordinates_1[0], coordinates_3[1] - coordinates_1[1]  
    
    new_vectors = np.transpose(np.array([new_v_1_2,
                                        new_v_1_3]))

    passage_matrix = np.rint(np.dot(new_vectors, np.linalg.inv(old_vectors)))

    old_1 = np.array(coordinates_dictionnary[1])
    new_1 = np.array(coordinates_1)
    
    for id, coordinates in coordinates_dictionnary.items():
        coordinates_dictionnary[id] = tuple(int(i) for i in np.matmul(passage_matrix, np.array(coordinates) - old_1) + new_1)
    
    return(coordinates_dictionnary)
    
if __name__ == '__main__':
    contents = Path('day_06_input.txt').read_text()
    pattern = r"([0-9]+)-((?:[0-9]|,)+)\n"
    vertices = re.findall(pattern, contents) 
    vertex_list = [(int(id), [int(aux_id) for aux_id in adjacent_ids.split(",")]) for id, adjacent_ids in vertices] 
    vertex_dict = get_vertex_dict(vertex_list)
    print(get_coordinates(vertex_dict, (47,30), (29,59), (56,35))[2026])




    
    
    
    