from pathlib import Path
import re

fresh_ingredients_content, ingredients_content = Path('./day_5_input.txt').read_text().split('\n\n')

fresh_ingredient_list = [tuple([int(id) for id in range.split('-')]) for range in fresh_ingredients_content.split('\n')]
fresh_ingredient_list.sort(key = lambda x : x[0])

total_span = 0
global_max = -1

for span_min, span_max in fresh_ingredient_list:
    if span_max > global_max:
        total_span += span_max - max(global_max + 1, span_min) + 1
        global_max = span_max

if __name__ == '__main__':
    print(total_span)





