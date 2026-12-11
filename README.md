# Advent Of Code 2026

My playing of 'Advent Of Code 2026' ...

## day 1

Python's Counter to the rescue, maybe later a solution without this 
luxurious class from collections....

## day 2 and 3

No worries, later more comments


## day 4

**CONFUSION**, waited a few days an tried again, fooled around with the
existing code and then decided to `rm day_04.py`.... and start over...

day 4, part 1 finished....

... and then part 2 was easy!


## day 5

part 1 was pretty straight forward, `combinations_with_replacement` from 
`itertools` did much of the heavy lifting. Only thing that went wrong that
we had to permutate the combinations, `permutaions` from the same library
to the rescue.

Reading the part 2 description made me worry about endless loops, perhaps
a `been_there_done_that` container might save me..., Let's go

That was fun, using a stack to track where we are and a dict to remeber what
we have done (sorry some comment lines in dutch)

