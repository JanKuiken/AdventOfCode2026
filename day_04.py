"""
Advent of Code 2026, day 4
"""
import aoc_lib as aoc

barcodes = aoc.lines_from_file('input_04.txt')

def handle_barcode(barcode):
    global total_number_of_instructions

    print('\nbarcode        :',  barcode)
    
    for instruction_length in range(1, len(barcode)+1):

        instruction = ['?'] * instruction_length         
        
        for pos in range(instruction_length):
            
            # using some fancy indexing of strings...
            
            possible_chars = set(barcode[pos : len(barcode) : instruction_length])
            # print('possible       :', instruction_length, pos, possible_chars)
            if '?' in possible_chars:
                possible_chars.remove('?')
            if len(possible_chars) > 1:
                instruction[pos] = '*'
            else:
                if len(possible_chars) == 0:
                    instruction[pos] = '?'
                else:
                    instruction[pos] = possible_chars.pop()
        
        if not '*' in instruction:
            print('instruction    :', "".join(instruction))
            total_number_of_instructions += len(instruction)
            print('total instr.   :', total_number_of_instructions)
            break


total_number_of_instructions = 0
for barcode in enumerate(barcodes):
    handle_barcode(barcode)

print(f'\n => answer part 1 : {total_number_of_instructions} \n')

# ===== Part 2 =================================================

super_barcode = "".join(barcodes)

total_number_of_instructions = 0
handle_barcode(super_barcode)

print(f'\n => answer part 2 : {total_number_of_instructions} \n')

