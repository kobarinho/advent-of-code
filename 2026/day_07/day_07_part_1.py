from pathlib import Path
import re

def get_coordinates(point : str ,
                     fixed_points : dict[str, tuple[int, int]],
                     vector_points : dict[str, tuple[str, int, int]],
                     halfway_points : dict[str, tuple[str, str]]) -> tuple[int, int]:
    
    if point in fixed_points:
        return fixed_points[point]

    if point in vector_points:
        anchor_point, dx, dy = vector_points[point]
        x, y = get_coordinates(anchor_point, fixed_points, vector_points, halfway_points)
        return (x + dx, y + dy)

    if point in halfway_points:
        pointA, pointB = halfway_points[point]
        x_a, y_a = get_coordinates(pointA, fixed_points, vector_points, halfway_points)
        x_b, y_b = get_coordinates(pointB, fixed_points, vector_points, halfway_points)
        return ((x_a + x_b)//2, (y_a + y_b)//2) 

if __name__ == '__main__':
    contents = Path('day_07_input.txt').read_text()
    pattern_fixed = r"([A-Z]+) is at ((?:[0-9]|\+|-)+),((?:[0-9]|\+|-)+)\n"
    pattern_vector = r"([A-Z]+) is ((?:[0-9]|\+|-)+),((?:[0-9]|\+|-)+) from ([A-Z]+)\n"
    pattern_halfway = r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)\n"
    fixed_points = {point: (int(x), int(y)) for point, x, y in re.findall(pattern_fixed, contents)}
    vector_points = {point: (anchor_point, int(dx), int(dy))for point, dx, dy, anchor_point in re.findall(pattern_vector, contents)}
    halfway_points = {point: (pointA, pointB) for point, pointA, pointB in re.findall(pattern_halfway, contents)}
    print (get_coordinates("SHOVEL", fixed_points, vector_points, halfway_points))