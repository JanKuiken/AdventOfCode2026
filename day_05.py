"""
Advent of Code 2026, day 5
"""
import aoc_lib as aoc
from itertools import combinations_with_replacement, permutations


#lines = aoc.lines_from_file('test_input_05.txt')
lines = aoc.lines_from_file('input_05.txt')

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
        return oct(current_integer_value)[2:] # strip the '0o' prefix oct() gives us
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
every_number_within_three_button_presses = set()

for number_of_pushes in [1,2,3]:
    for selected_buttons in combinations_with_replacement(buttons, number_of_pushes):
        for pushed_buttons in permutations(selected_buttons):
        
            value = "0"
            for pushed in pushed_buttons:
                value = handle_button(value, pushed)
            every_number_within_three_button_presses.add(int(value))


answer_1 = sum(int(si) for si in list(every_number_within_three_button_presses))

print(f'\n => answer part 1 : {answer_1} \n')

# ===== Part 2 =================================================

# hmm,...
# five digits value's are not valid
# endless loops are a danger   (for instance '7', 'bksp', '7', 'bksp', ......)

# we are going depth-first:
#  - a queue remembers where we are are and how we got there
#  - buttons are handled in the order given
#  - a dictionary (key is value) remembers buttons pressed

# create confienience dictionary:
next_button = {k:v for k,v in zip([None] + buttons, buttons+['done'])}
aoc.pprint(next_button)

from collections import deque
# hmm..., a deque has not a peek method.., let's roll our own.
def peek(a_deque):
    value = a_deque.pop()
    a_deque.append(value)
    return value

# initialize our stuff
stack = deque()
history = dict()
stack.append('0')     # we start at 0 (as a string)
history['0'] = None   # we haven't yet pushed any button '0'


while (True):         # continue always untill we'll 'break'

    current_value = peek(stack)

    # this is the end...
    if current_value == '0' and next_button[history['0']] == 'done':
        history['0'] = 'done'  # only to finalize the administration
        break
        
    # now we go into the deep...
    # press the next button for the current value

    button_to_press = next_button[history[current_value]]
    history[current_value] = button_to_press
    
    # print(current_value, button_to_press)

    if button_to_press == 'done':
    
        # we are done for this button, let's back track
        stack.pop()

    else:
    
        new_value = handle_button(current_value, button_to_press)

        if len(str(new_value)) >= 5:
            # don't bother we'll try the next button
            pass
        elif new_value in history.keys():
            # don't bother we'll be there on our way back
            pass
        else:
            # we are going deeper...
            stack.append(new_value)
            history[new_value] = None   


print("we are done")
answer_2 = sum(int(i) for i in history.keys())

print(f'\n => answer part 2 : {answer_2} \n')

