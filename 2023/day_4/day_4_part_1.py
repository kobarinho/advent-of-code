from pathlib import Path
import re

input_content = Path('./day_4_example.txt').read_text().split('\n')
pattern = r": +((?:[0-9 ])+) \| +((?:[0-9 ])+)"

sum = 0

for line in input_content: 
    winning_numbers_string, card_numbers_string = re.findall(pattern, line)[0]
    winning_numbers : set[int] = set([int(num) for num in re.split(r" +", winning_numbers_string)])
    card_numbers : set[int] = set([int(num) for num in re.split(r" +", card_numbers_string)])
    winning_card_numbers : set[int] = card_numbers.intersection(winning_numbers)
    card_score = 2**(len(winning_card_numbers) - 1) if winning_card_numbers else 0
    sum += card_score

if __name__ == '__main__':
    print(sum)
    
    



    

