from pathlib import Path
import re

import numpy as np

input_content = Path('./day_8_input.txt').read_text().split('\n')
pattern = r"([0-9]+),([0-9]+),([0-9]+)"

junction_list = [tuple(int(x) for x in re.findall(pattern, line)[0]) for line in input_content]

distance_list = [((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2, i, j) for i, (x1, y1, z1) in enumerate(junction_list) for j, (x2, y2, z2) in enumerate(junction_list) if i < j]
sorted_distances = sorted(distance_list, key = lambda x : x[0])

circuit_dictionnary = {index : {index} for index in range(len(junction_list))}

def link_junctions (index1 : int, index2 : int, index_dictionnary):
    joint_set = index_dictionnary[index1] | index_dictionnary[index2]
    for index_in_joint_set in joint_set:
            index_dictionnary[index_in_joint_set] = joint_set

last_updated_i, last_updated_j = 0, 0
    
for (distance, i, j) in sorted_distances:
    link_junctions(i, j, circuit_dictionnary)    
    if len(circuit_dictionnary[0]) == len(junction_list):
        last_updated_i, last_updated_j = i, j
        break

if __name__ == '__main__':
    print(junction_list[last_updated_i][0] * junction_list[last_updated_j][0])
      

    
