"""
Advent of Code 2026, day 8
"""
import aoc_lib as aoc

#lines = aoc.lines_from_file('test_input_08.txt')
lines = aoc.lines_from_file('input_08.txt')

# parse the input
seed   =     lines[0].split(': ')[-1]
start  = int(lines[1].split(': ')[-1])
length = int(lines[2].split(': ')[-1])

print('seed, start, length :', seed, start, length)

total_length_required = start + length

# for Python convinience change seed string to a list of chars
seed = [c for c in seed]
extended_seed = seed.copy()

step = 1
while(True):
    if len(extended_seed) > total_length_required:
        break
    # extend the seed according the algorithm...
    extension = extended_seed[step - 1: step - 1 + step]
    extension.reverse()
    extended_seed += extension
    print(step - 1, step - 1 + step, ''.join(extended_seed), len(extended_seed))
    step += 1

answer_1 = ''.join(extended_seed[start-1 : start-1+length])

print(f'\n => answer part 1 : {answer_1} \n')

# ===== Part 2 =================================================

answer_2 = None

print(f'\n => answer part 2 : {answer_2} \n')

