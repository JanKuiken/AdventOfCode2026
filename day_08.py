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

print('seed, start, length :', seed, start, length)


def is_copied_from_index(index):
    k = index - len(seed) 
    float_n = (-1 + sqrt(1+8*k)) / 2
    n = int(float_n)
    if float_n > n:
        n += 1
    extended_length = len(seed) + (n * (n + 1)) // 2
    delta = extended_length - index
    copied_from_index = n + delta
    return copied_from_index

def is_copied_from_seed_index(index):
    while index > len(seed):
        index = is_copied_from_index(index)
    return index

def password(start, length):
    password = ''
    for index in range(start, start + length):
        seed_index = is_copied_from_seed_index(index)
        password += seed[seed_index -1]
    return password


print(f'\n => answer part 1 : {password(start, length)} \n')

# ===== Part 2 =================================================

a_whole_lot = 100_000_000_000_000  # dat is echt heel veul...
start += a_whole_lot

print('start for part 2 :', start)

print(f'\n => answer part 2 : {password(start, length)} \n')

