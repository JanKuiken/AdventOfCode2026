"""
Advent of Code 2026, day 1
"""
from collections import Counter

import aoc_lib as aoc


lines = aoc.lines_from_file('input_01.txt')
numbers = [int(s) for s in lines]

c = Counter(numbers)

first_five = c.most_common(5)
print(first_five)   # for manually checking...

answer_1 = first_five[0][0] * first_five[1][0] * first_five[2][0]  

print('\n => answer part 1 :', answer_1)


# meh, disappointment, Counter has no method least_common...
# let's make a list with tulips (count, number), and sort it

l = [(count, number) for number, count in c.items() ]
l.sort()
print(l[:5])   # for manually checking...

answer_2 = l[0][1] * l[1][1] * l[2][1]  

print('\n => answer part 2 :', answer_2)



# ok, let's do it again without collections.Counter...

print("\n without the luxurious collections.Counter")

counting = {}
for number in numbers:
    if number in counting.keys():
        counting[number] += 1
    else:
        counting[number] = 1

l = [(v,k) for k,v in counting.items()]
l.sort()

answer_2 = l[0][1] * l[1][1] * l[2][1]  
answer_1 = l[-1][1] * l[-2][1] * l[-3][1]  

print('\n => answer part 1 :', answer_1)
print('\n => answer part 2 :', answer_2)


