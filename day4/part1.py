import sys

def get_instruction_bf(barcode):
    for i in range(1, len(barcode) + 1):
        matches = True
        pattern = barcode[0:i]
        for next_seq_index in range(i, len(barcode) + 1, i):
            for j in range(next_seq_index, min(next_seq_index+i, len(barcode))):
                n_c = barcode[j]
                c = pattern[j-next_seq_index]
                if n_c == "?":
                    continue
                if c != n_c:
                    if c == "?":
                        pattern[j-next_seq_index] = n_c
                    elif c != n_c:
                        matches = False
                        break
        if matches:
           return pattern
    return barcode 

def part1(barcodes):
    total_instructions = 0
    for b in barcodes:
        instruction = get_instruction_bf(b)
        total_instructions += len(instruction)
        print(b, instruction)

    return total_instructions

if len(sys.argv) < 2:
    raise IndexError("filename is a required argument")
filename = sys.argv[1]
fp = open(filename, 'r')
barcodes = [list(l.strip()) for l in fp.readlines()]
print(part1(barcodes))
