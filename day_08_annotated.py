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

# ===== Part 1 =================================================

# part 1 is pretty straight forward, we extend the seed to
# the length required to retrieve the password...

total_length_required = start + length

# for Python convinience change seed string to a list of chars
list_seed = [c for c in seed]
extended_list_seed = list_seed.copy()

step = 1
while(True):
    if len(extended_list_seed) > total_length_required:
        break
    # extend the seed according the algorithm...
    extension = extended_list_seed[step - 1: step - 1 + step]
    extension.reverse()
    extended_list_seed += extension
    # print(step - 1, step - 1 + step, ''.join(extended_seed), len(extended_seed))
    step += 1

answer_1 = ''.join(extended_list_seed[start-1 : start-1+length])

print(f'\n => answer part 1 : {answer_1} \n')

# ===== Part 2 =================================================

from math import sqrt

password = None

a_whole_lot = 0
a_whole_lot = 100_000_000_000_000


start += a_whole_lot

print('\n\n')
print(''.join(seed))
print('\n\n')


def total_length_after_n_extensions(n):
    return (  len(seed) + n * (n+1)/2 )    

def is_copied_from_index(index):
    """
    the k-th char of the extended password is copied from a char earlier
    in the password, can we find the index of that char...?
    
    some examples from the elves example....
        (note: our Python indeces start at 0, while Elves indeces start at 1
               in this function and it's comment we use indices start at 0)
    
    from the example:
        index 5 in copied from index 0                    step n = 1
        index 6,7 are copied from 2,1                     step n = 2
        index 8,9,10 are copied from 4,3,2                step n = 3
        index 11,12,13,14 are copied from 6,5,4,3         step n = 4
        ...
        ...
        
    at the n-th extension step the extended password has length:
        len_password = (len(seed) + n * (n+1)) / 2
        # why..., because i know... bad,...
        
    lets type out the first six extensions
    
    index     1  2  3  4  5  6  7  8  9  10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28
    seed      a  b  c  d  e    
    step 1   *a* b  c  d  e  a
    step 2    a *b  c* d  e  a  c  b
    step 3    a  b *c  d  e* a  c  b  e  d  c
    step 4    a  b  c *d  e  a  c* b  e  d  c  c  a  e  d
    step 5    a  b  c  d *e  a  c  b  e  d* c  c  a  e  d  d  e  b  c  a  e
    step 6    a  b  c  d  e *a  c  b  e  d  c  c* a  e  d  d  e  b  c  a  e  c  c  d  e  b  c  a

    so..  index 6  ('a') is copied from index 1
          index 7  ('a') is copied from index 3
          index 8  ('b') is copied from index 2
          ...
          index 15 ('d') is copied from index 4 
          ...
          index 26 ('b') is copied from index 8 (which is copied from index 2)
          index 27 ('c') is copied from index 7 (which is copied from index 3)
          index 28 ('a') is copied from index 6 (which is copied from index 1)

    let's stay modiest for this function and find only the first index a certain index
    is copied from.... ie.
        6  -> 1
        7  -> 3
        8  -> 2
        15 -> 4
        26 -> 8
        27 -> 7
        28 -> 6
    """
    
    # find how many extensions steps we must take to reach index k
    k = index - len(seed) # substract the seed length
                           # we are now interested in the 1+2+3+....+n stuff
    print('bah,', k, index, len(seed))
    float_n = (-1 + sqrt(1+8*k)) / 2
    n = int(float_n)
    if float_n > n:
        n += 1
    len_extended = len(seed) + (n * (n + 1)) // 2
    delta = index - (len_extended - n)
    copied_from_index = 2 * n - delta


    print(f'{index:10}{k:10}{float_n:10.5}{n:10}{len_extended:10}{delta:10}{copied_from_index:10}')
    
    return copied_from_index

print('     index         k   float_n         n   len_ext     delta      from')
print()
for index in range(9,29):
    is_copied_from_index(index)


def is_copied_ultimatly_from_index(index):
    print('is_copied_ultimatly_from_index', is_copied_ultimatly_from_index)
    while index > len(seed):
        index = is_copied_from_index(index)
    return index

password = ''
for index in range(start, start + length):
    print(index)
    password += seed[is_copied_ultimatly_from_index(index) -1 ] # -1 omdat Python begint met index 0

print(f'\n => answer part 2 : {password} \n')

