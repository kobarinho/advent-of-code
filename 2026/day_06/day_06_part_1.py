from pathlib import Path
import re

def get_vertex_dict (vertex_list : list[tuple[int, set[int]]]) -> dict[int, set[int]]:
    vertex_dict = {}
    for id, adjacent_ids in vertex_list:
        vertex_dict.setdefault(id, set())
        for aux_id in adjacent_ids:
            vertex_dict.setdefault(aux_id, set())
            vertex_dict[id].add(aux_id)
            vertex_dict[aux_id].add(id)
    return vertex_dict

def delete_id (id : int, vertex_dict : dict[int, set[int]]) -> None:
    for aux_id in vertex_dict.pop(id):
        vertex_dict[aux_id].remove(id)

def remove_rim (vertex_dict : dict[int, set[int]]) -> None:
    rim = [id for id, adjacent_ids in vertex_dict.items() if len(adjacent_ids) < 4]
    for id in rim:
        delete_id(id, vertex_dict)

if __name__ == '__main__':
    contents = Path('day_06_input.txt').read_text()
    pattern = r"([0-9]+)-((?:[0-9]|,)+)\n"
    vertices = re.findall(pattern, contents) 
    vertex_list = [(int(id), [int(aux_id) for aux_id in adjacent_ids.split(",")]) for id, adjacent_ids in vertices] 
    vertex_dict = get_vertex_dict(vertex_list)
    while len(vertex_dict) > 1:
        remove_rim(vertex_dict)
    print(*vertex_dict)
    
    