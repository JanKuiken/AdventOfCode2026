"""
Advent of Code 2026, day 8
"""
import aoc_lib as aoc
from math import sqrt

lines = aoc.lines_from_file('input_08.txt')

# parse the input
seed   =     lines[0].split(': ')[-1]
start  = int(lines[1].split(': ')[-1])
length = int(lines[2].split(': ')[-1])

# two functions, see day_08_with_comments.py for some details

def is_copied_from_index(index):
    k = index - len(seed) 
    float_n = (-1 + sqrt(1+8*k)) / 2
    n = int(float_n)
    if float_n > n:
        n += 1
    len_extended = len(seed) + (n * (n + 1)) // 2
    delta = index - (len_extended - n)
    copied_from_index = 2 * n - delta
    return copied_from_index

def is_copied_ultimatly_from_index(index):
    while index > len(seed):
        index = is_copied_from_index(index)
    return index

# let's go...
password = ''
for index in range(start, start + length):
    password += seed[is_copied_ultimatly_from_index(index) -1]

print(f'\n => answer part 1 : {password} \n')


# ===== Part 2 =================================================

a_whole_lot = 100_000_000_000_000  # dat is echt heel veul...
start += a_whole_lot

password = ''
for index in range(start, start + length):
    password += seed[is_copied_ultimatly_from_index(index) -1]

print(f'\n => answer part 2 : {password} \n')

