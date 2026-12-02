"""
Advent of Code 2026, day 2
"""

from itertools import product
from collections import Counter

import aoc_lib as aoc


def determine_distance(c1, c2):
    """
    determine forward distance between two colors,
    because of the repetitive nature of railroad, this is constant
    for a given start and end color
    """
    s = 'roygbvroygbv' # two times the repetive pattern
    pos1 = -1
    pos2 = -1
    for i,c in enumerate(s):
        if pos1 < 0 :
            if c1 == c :
                pos1 = i
        else:
            if c2 == c :
                pos2 = i
                break
    return pos2 - pos1

# create a distance table for each possible color combination
distance_table = { (c1,c2) : determine_distance(c1,c2)
                   for c1,c2 in product('roygbv', repeat=2) }

def total_distance(program):
    """
    run the robots program and count the steps...
    """
    current = 'r'
    total = 0
    for c in program:
        total += distance_table[(current, c)]
        current = c
    return total


lines = aoc.lines_from_file('input_02.txt')
program = lines[0]
answer_1 = total_distance(program)

print(f'\n => answer part 1 : {answer_1} \n')

# ===== Part 2 =================================================

# we have to re-arange our program...
# look at the railroad pattern : "roygbvroygbv.......
# check the colors in our program...

c = Counter(program)
print(c.keys(), 'distinct colors:', len(c.keys()))

# aha, we are missing the color 'y', this might influence our approach...
# unite the colors for six step distances...
# optimize inter color steps...  
#  - first all 'r' colors
#  - then all our 'v' (inter color step 5)
#  - then all our 'b' (inter color step 5)
#  - then all our 'g' (inter color step 5)
#  - then all our 'y' (inter color step 5)
#  - then all our 'o' (inter color step 5)

rearagened_program =   'r' * c['r']  \
                     + 'v' * c['v']  \
                     + 'b' * c['b']  \
                     + 'g' * c['g']  \
                     + 'y' * c['y']  \
                     + 'o' * c['o']  

# don't think the missing color is of importance...

answer_2 = total_distance(rearagened_program)

print(f'\n => answer part 2 : {answer_2} \n')

