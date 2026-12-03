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
# what could it do anyway...?

aoc.TableCell.max_row = rows
aoc.TableCell.max_col = cols

lr = aoc.TableCell(rows-1, cols-1) # short for lower-right
print(lr, forest[lr.row][lr.col])

for cell in aoc.TableCell.iterate():
    if forest[cell.row][cell.col] == '#':
        to_lr = lr - cell
        drow = to_lr.row
        dcol = to_lr.col
        for vector_row in range(1, drow+1):
            for vector_col in range(1, dcol+1):
                v1 = aoc.TableCell( vector_row, vector_col)
                v2 = aoc.TableCell( vector_col,-vector_row)
                pos1 = cell + v1
                pos2 = cell + v2
                pos3 = cell + v1 + v2
                if      pos1.isInbounds()  \
                    and pos2.isInbounds()  \
                    and pos3.isInbounds() :

                    if      forest[pos1.row][pos1.col] == '#'  \
                        and forest[pos2.row][pos2.col] == '#'  \
                        and forest[pos3.row][pos3.col] == '#' :

                           # we have found a square!                            
                            squares += 1


print(f'\n => answer part 2 : {squares} \n')







