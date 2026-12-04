"""
Advent of Code 2026, day 3
"""

import aoc_lib as aoc


forest = aoc.matrix_from_file('input_03.txt')

rows = len(forest)
cols = len(forest[0])
print(f'rows : {rows}, cols : {cols}')

# let's find squares!
squares = 0
for col in range(cols-1):
    for row in range(rows-1):
        if forest[row][col] == '#':
            max_square_size = min([cols-col, rows-row])
            for s in range(1, max_square_size):
                if     forest[row+s][col  ] == '#'  \
                   and forest[row  ][col+s] == '#'  \
                   and forest[row+s][col+s] == '#' :
                   
                   # we have found a square!
                   squares += 1

print(f'\n => answer part 1 : {squares} \n')

# ===== Part 2 =================================================

# hmm, this is skewed...
# should we use our TableCell class from previous years...?

aoc.TableCell.max_row = rows
aoc.TableCell.max_col = cols

# let's find skewed squares!
squares = 0
for cell in aoc.TableCell.iterate():
    if forest[cell.row][cell.col] == '#':

        # take care with the ranges we want to check...
        #
        #      ..................
        #      ....#_____________    # - current cell
        #      .....__1__________    _ - total area to check (
        #      ....._____________    1 - first pos to check (three left, one down)
        #      ...2._____________    2 - second pos to check (one right, three down)
        #      ....._3___________    3 - third pos to check (two left, four down)
        #      ....._____________ 
        #

        for vector_row in range(0, rows - cell.row):
            for vector_col in range(1, cols - cell.col):

                v1 = aoc.TableCell(vector_row, vector_col)
                pos1 = cell + v1
                if forest[pos1.row][pos1.col] == '#':

                    # rotate vector 90 degrees clockwise
                    v2 = aoc.TableCell(vector_col,-vector_row)
                    pos2 = cell + v2

                    if pos2.isInbounds() and forest[pos2.row][pos2.col] == '#':

                        pos3 = cell + v1 + v2
    
                        if pos3.isInbounds() and forest[pos3.row][pos3.col] == '#':

                            # we have found a square!                            
                            squares += 1


print(f'\n => answer part 2 : {squares} \n')


