"""
Advent of Code 2026, day 5
"""
import aoc_lib as aoc
from itertools import combinations_with_replacement, permutations


lines = aoc.lines_from_file('test_input_05.txt')
#lines = aoc.lines_from_file('input_05.txt')

# clean up the input a bit
print('raw data :', lines)
buttons = lines[0].split(' ')
print('splitted strings :', buttons)
for i, button in enumerate(buttons):
    buttons[i] = button.removeprefix('[')
for i, button in enumerate(buttons):
    buttons[i] = button.removesuffix(']')
print('cleaned up buttons :', buttons)


def handle_button(current_value, button):
    """
    We are going to handle the button pressed on the current value:
        - the current value is a string representing a integer value
        - the button is the cleaned up value from the input
    Return value is the updated integer value, also returned as a string
    """
    current_integer_value = int(current_value)

    if button == 'bksp':
        if len(current_value) > 1:
            return current_value[:-1]
        else:
            return '0'
    elif button == 'oct':
        return oct(current_integer_value)[2:]
    elif '->' in button:
        i1_str, i2_str = button.split('->')
        return current_value.replace(i1_str, i2_str)
    elif button[0] == '/':
        divider = int(button[1:])
        return str(current_integer_value // divider)
    elif button[0] == '*':
        multiplier = int(button[1:])
        return str(current_integer_value * multiplier)
    else:
        # ff checken of we een integer representatie hebben...
        if str(int(button)) == button:
            return str(int(current_value + button))
        else:
            raise ValueError('oops, should not have happened....')

# oke let's go
start_value = "0"
every_number_within_three_button_presses = set()
every_number_within_three_button_presses.add(int(start_value))

bah = dict()

for number_of_pushes in [1,2,3]:

    for selected_buttons in combinations_with_replacement(buttons, number_of_pushes):
        for pushed_buttons in permutations(selected_buttons):
        
            value = "0"
            for pushed in pushed_buttons:
                value = handle_button(value, pushed)
            every_number_within_three_button_presses.add(int(value))

            bah[value] = pushed_buttons

ks = bah.keys()
ks = list(int(k) for k in ks)
ks.sort()
for k in ks:
    print(k, bah[str(k)])

answer_1 = sum(int(si) for si in list(every_number_within_three_button_presses))

print(f'\n => answer part 1 : {answer_1} \n')

# ===== Part 2 =================================================

answer_2 = None

print(f'\n => answer part 2 : {answer_2} \n')

