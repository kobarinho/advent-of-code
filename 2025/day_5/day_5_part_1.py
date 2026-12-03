from pathlib import Path
import re

fresh_ingredients_content, ingredients_content = Path('./day_5_input.txt').read_text().split('\n\n')

fresh_ingredient_list = [tuple([int(id) for id in range.split('-')]) for range in fresh_ingredients_content.split('\n')]
ingredient_list = [int(id) for id in ingredients_content.split('\n')] 

def is_fresh (ingredient: int, fresh_ingredient_list: list[tuple[int, int]]) -> bool:
    result = False
    for range_min, range_max in fresh_ingredient_list:
        if ingredient >= range_min and ingredient <= range_max:
           result = True
    return result

fresh_ingredient_count = 0

for ingredient in ingredient_list:
    fresh_ingredient_count += is_fresh(ingredient, fresh_ingredient_list)

if __name__ == '__main__':
    print(fresh_ingredient_count)


