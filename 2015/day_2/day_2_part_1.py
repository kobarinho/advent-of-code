from pathlib import Path
import re

input_content = Path('./day_2_input.txt').read_text()
pattern = r"([0-9]+)x([0-9]+)x([0-9]+)\n"
gift_list = [[int(x) for x in gift] for gift in re.findall(pattern, input_content)]

total_paper = 0
for gift in gift_list:
    l, w, h = gift
    total_paper += 2 * (l*w + w*h + h*l) + min(l*w, w*h, h*l)

if __name__ == '__main__':
    print(total_paper)
