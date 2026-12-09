"""
Advent of Code 2026, day 4
"""
import aoc_lib as aoc

barcodes = aoc.lines_from_file('input_04.txt')


def check_instruction(instruction, barcode):
    """
    """
    result = True
    dus = instruction * 10 # should be enough
    for c_barcode, c_instruction in zip(barcode, dus):
        if c_barcode != '?' and c_barcode != c_instruction:
            result = False
            break
    return result

# test our check_instruction function with the test data....
test_barcodes = ['rgbrgbrgbr',  '?rv', 'o??v???y', '??bg?v??', '??b?????', '???']
test_answers  = [['r','g','b'], 'vr' , 'ovyvo',    'bvbg',     ['b']     , '?']

for barcode, instruction in zip(test_barcodes, test_answers):
    print(barcode, instruction, check_instruction(instruction, barcode))

# oke the real stuff...

total_number_of_instructions = 0


def handle_barcode(barcode):
    global total_number_of_instructions

    print('\nbarcode        :', ib, barcode)
    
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


for ib, barcode in enumerate(barcodes):
    handle_barcode(barcode)

print(f'\n => answer part 1 : {total_number_of_instructions} \n')

# ===== Part 2 =================================================

super_barcode = "".join(barcodes)

total_number_of_instructions = 0
handle_barcode(super_barcode)

print(f'\n => answer part 2 : {total_number_of_instructions} \n')

