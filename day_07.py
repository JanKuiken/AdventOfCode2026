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

debug_rules = {}
for k,v in is_at.items(): debug_rules[k] = v
for k,v in is_from.items(): debug_rules[k] = v
for k,v in is_between.items(): debug_rules[k] = v



indent = 0
# lets try to get location 'SHOVEL',  
def solve(location):
    global indent
    indent += 1
    indent_str = ' ' * indent
    retval = None

    print(indent_str, 'solve :', location)

    if location in is_at.keys():

        retval = is_at[location]        

    elif location in is_from.keys():

        print(indent_str, 'location_from :', location, is_from[location])
        vector = is_from[location]['vector']
        location_from = solve(is_from[location]['from'])
        print(indent_str, 'location_from:', location_from, 'vector :', vector)
        location = tuple( [ location_from[0] + vector[0], 
                            location_from[1] + vector[1] ] )
        retval = location

    elif location in is_between.keys():

        loc_1 = solve(is_between[location]['loc_1'])
        loc_2 = solve(is_between[location]['loc_2'])
        retval = tuple( [ (loc_1[0] + loc_2[0]) // 2, 
                          (loc_1[1] + loc_2[1]) // 2 ] )

    if retval == None:
        raise valueError('meh_2')

    return retval

    
answer_1 = solve('SHOVEL')

print(f'\n => answer part 1 : {answer_1} \n')

# ===== Part 2 =================================================

answer_2 = None

print(f'\n => answer part 2 : {answer_2} \n')

