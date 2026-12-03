from pathlib import Path
import re

input_content = Path('./day_4_input.txt').read_text().split('\n')
pattern = r": +((?:[0-9 ])+) \| +((?:[0-9 ])+)"

number_of_cards = len(input_content)
cards_dict = {i : 1 for i in range(number_of_cards)}

def get_card_score(winning_numbers_aux : set[int], card_numbers_aux : set[int]) -> int:
    return len(card_numbers_aux.intersection(winning_numbers_aux))


for index, line in enumerate(input_content):
    winning_numbers_string, card_numbers_string = re.findall(pattern, line)[0]
    winning_numbers : set[int] = set([int(num) for num in re.split(r" +", winning_numbers_string)])
    card_numbers : set[int] = set([int(num) for num in re.split(r" +", card_numbers_string)])
    for copy_index in range(index + 1, index + 1 + get_card_score(winning_numbers, card_numbers)):
        if copy_index in range(number_of_cards):
            cards_dict[copy_index] += cards_dict[index]

if __name__ == '__main__':
    print(sum([cards_dict[x] for x in cards_dict]))    
    
    

    


