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
        corners.append(k)

# find coordinates for each light
coordinates = {}
reverse_coor = {}

# start with one of the corners and set in at (0,0)
coordinates[corners[0]] = (0,0)
reverse_coor[(0,0)] = corners[0]
corner_x, corner_y = list(connections[corners[0]])
# set neighbours
coordinates[corner_x] = (1,0)
coordinates[corner_y] = (0,1)
reverse_coor[(1,0)] = corner_x
reverse_coor[(0,1)] = corner_y

# first some functions...
def find_edge(neighbour):
    for k in keys:
        if not k in coordinates.keys():
            if neighbour in connections[k]:
                if len(connections[k]) < 4:
                    return k
    raise ValueError("meh")

def find_other(neigh1, neigh2):
    for k in keys:
        if not k in coordinates.keys():
            if neigh1 in connections[k] and neigh2 in connections[k]:
                return k
    raise ValueError("meh2")


# edges
x = 2
while True:
    corner_x = find_edge(corner_x)
    coordinates[corner_x] = (x,0)
    reverse_coor[(x,0)] = corner_x
    x += 1
    if corner_x in corners:
        break
y = 2
while True:
    corner_y = find_edge(corner_y)
    coordinates[corner_y] = (0,y)
    reverse_coor[(0,y)] = corner_y
    y += 1
    if corner_y in corners:
        break

# the rest
for x in range(1,41):
    for y in range(1,41):
        other = find_other(reverse_coor[(x-1,y)], reverse_coor[(x,y-1)])
        coordinates[other] = (x,y)
        reverse_coor[(x,y)] = other

print(coordinates[1])
print(coordinates[2])
print(coordinates[3])
print(coordinates[2026])

print("our coordinates")
print("1->2", '(', coordinates[2][0] - coordinates[1][0], ' , ', coordinates[2][1] - coordinates[1][1], ')')
print("1->3", '(', coordinates[3][0] - coordinates[1][0], ' , ', coordinates[3][1] - coordinates[1][1], ')')

print("elves coordinates")
print("1->2", '(' , 29-47, ' , ', 59-30, ')')
print("1->3", '(' , 56-47, ' , ', 35-30, ')')

# manually seen that we should mirror around the y-axis..  (x -> -x)
for k in keys:
    coordinates[k] = ( -coordinates[k][0], coordinates[k][1] )

print("our coordinates")
print("1->2", '(', coordinates[2][0] - coordinates[1][0], ' , ', coordinates[2][1] - coordinates[1][1], ')')
print("1->3", '(', coordinates[3][0] - coordinates[1][0], ' , ', coordinates[3][1] - coordinates[1][1], ')')

print("elves coordinates")
print("1->2", '(' , 29-47, ' , ', 59-30, ')')
print("1->3", '(' , 56-47, ' , ', 35-30, ')')

# manually seen that we should shift (13, 4) to (47,30)
# manually seen that we should mirror around the y-axis..  (x -> -x)
for k in keys:
    coordinates[k] = ( coordinates[k][0] + (47+13), coordinates[k][1] + (30-4))

print(coordinates[1])
print(coordinates[2])
print(coordinates[3])
print(coordinates[2026])












answer_2 = None

print(f'\n => answer part 2 : {answer_2} \n')

