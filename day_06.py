"""
Advent of Code 2026, day 6
"""
import aoc_lib as aoc
from collections import deque, Counter

#lines = aoc.lines_from_file('test_input_06.txt')
lines = aoc.lines_from_file('input_06.txt')

# convert the data to a dict with key=number, value=list of numbers
connections = {}
for line in lines:
    key, numbers = line.split('-')
    key = int(key)
    numbers =set([int(i) for i in numbers.split(',')])
    connections[key] = numbers

# add the reversed connections
keys = list(connections.keys())
for k in keys:
    v = connections[k]
    for item in v:
        if item in connections.keys():
            connections[item].add(k)
        else:
            connections[item] = set([k])

# update keys
keys = list(connections.keys())

# aoc.pprint(connections)
print(len(connections))

# but but but, how is the centre defined....?
# - the point which can connect to all other points with the least connections?
# we have ~1.7k points, ie. ~3M (1.7k^2) distances
# or a kind of BFS (breadth first search alogorithm)

max_distance = {}
for k in keys:
    distances = {}
    distances[k] = 0
    togo = deque()
    togo.appendleft(k)
    while len(togo):
        current = togo.pop()
        next_distance = distances[current] + 1
        for neighbour in connections[current]:
            #print(neighbour)
            if not neighbour in distances.keys():
                togo.appendleft(neighbour)
                distances[neighbour] = next_distance
                #print(togo, distances.keys())
            else:
                distances[neighbour] = min(distances[neighbour], next_distance)

    max_distance[k] = max(distances.values())

min_distance = min(max_distance.values())
for k,v in max_distance.items():
    if v == min_distance:
        print(k,v)
        answer_1 = k

print(f'\n => answer part 1 : {answer_1} \n')

# ===== Part 2 =================================================


# probably we have a square grid of size 41x41 (41 * 41 = 1681)

print('find the corners:')
corners = []
for k in keys:
    if len(connections[k]) == 2:
        print(k, connections[k])    
        corner.append(k)

# find coordinates for each light
coordinates = {}
# start with one of the corners and set in at (0,0)
coordinates[corners[0]] = (0,0)
# fill the x-axis
x = 1
search_for = 
while True:
    pass    


answer_2 = None

print(f'\n => answer part 2 : {answer_2} \n')

