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

CONNECTION_NUMBER = 1000

for (distance, i, j) in sorted_distances[:CONNECTION_NUMBER]:
    link_junctions(i, j, circuit_dictionnary)

final_circuit_set = set(tuple(circuit) for circuit in circuit_dictionnary.values())

if __name__ == '__main__':
    print(sorted([len(circuit) for circuit in final_circuit_set], reverse = True))
      

    
