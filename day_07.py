"""
Advent of Code 2026, day 7
"""
import aoc_lib as aoc


#lines = aoc.lines_from_file('test_input_07.txt')
lines = aoc.lines_from_file('input_07.txt')

# parse the input..
is_at = dict()
is_from = dict()
is_between = dict()

for line in lines:
    if 'is at' in line:
        location, coordinates = line.split(' is at ')
        coordinates = tuple([int(i) for i in coordinates.split(',')])
        is_at[location] = coordinates 
    elif 'from' in line:
        location, remainder = line.split(' is ')
        coordinates, loc_from = remainder.split(' from ')
        coordinates = tuple([int(i) for i in coordinates.split(',')])
        is_from[location] = {'from' : loc_from, 'vector' : coordinates}
    elif 'between' in line:
        location, remainder = line.split(' is between ')
        loc_1, loc_2 = remainder.split(' and ')
        is_between[location] = {'loc_1' : loc_1, 'loc_2' : loc_2}
    else:
        raise valueError('meh')


# aoc.pprint(is_at)
# aoc.pprint(is_from)
# aoc.pprint(is_between)

# lets try to get location 'SHOVEL',

solved_locations = {}
  
def solve(location):
    retval = None
    global solved_locations

    if location in is_at.keys():

        retval = is_at[location]        

    elif location in is_from.keys():

        vector = is_from[location]['vector']
        location_from = solve(is_from[location]['from'])
        retval = tuple( [ location_from[0] + vector[0], 
                          location_from[1] + vector[1] ] )

    elif location in is_between.keys():

        loc_1 = solve(is_between[location]['loc_1'])
        loc_2 = solve(is_between[location]['loc_2'])
        retval = tuple( [ (loc_1[0] + loc_2[0]) // 2, 
                          (loc_1[1] + loc_2[1]) // 2 ] )

    if retval == None:
        raise ValueError('meh_2')

    solved_locations[location] = retval
    return retval


part = 1    
answer_1 = solve('SHOVEL')

print(f'\n => answer part 1 : {answer_1} \n')

# ===== Part 2 =================================================

part = 2
part2_rules = {}
for k,v in is_at.items(): part2_rules[k] = (k,v)
for k,v in is_from.items(): part2_rules[k] = (k,v)
for k,v in is_between.items(): part2_rules[k] = (k,v)

print(len(lines))
print(len(is_at))
print(len(is_from))
print(len(is_between))
print(len(is_at) + len(is_from) + len(is_between))
print(len(part2_rules))
print('is raar....')

letters_list = []
letters_set = set()
for line in lines:
    parts = line.split(' ')
    letters_list.append(parts[0])
    letters_set.add(parts[0])
print(len(letters_list))
print(len(letters_set))

from collections import Counter
c = Counter(letters_list)
aoc.pprint(c.most_common())

# aha, we hebben voor ca. 100 locations meerdere regels en
# voor 1 locatie ('QBMPGH') zelfs drie.
# Omdat de regels in dicts zijn gezet vallen sommige regels weg, dat
# was voor Part 1 geen probleem, wellicht is het hier een clue

# $ grep QBMPGH  input_07.txt 
# QBMPGH is between BQMCT and VJMR
# QBMPGH is between QHJSJ and BKH
# QBMPGH is +177,+84 from QWSN

# gokje, kijkje...
# al deze posities lossen niet op (raise ValueError('meh_2') in solve)

# welke posities lossen wel op, aanpassing in solve voor part 2...
# denk nog even na over de hint in de beschrijving van part 1 :

#  "  As he hands you the document from the inside of his hat, the Elf 
#     warns you to be careful; there are a lot of extra unrelated 
#     instructions in there for non-shovel things. 




answer_2 = None

print(f'\n => answer part 2 : {answer_2} \n')





