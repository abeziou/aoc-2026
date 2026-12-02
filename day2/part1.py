import sys

RAINBOW_MAP = {
    'r': 0,
    'o': 1,
    'y': 2, 
    'g': 3,
    'b': 4,
    'v': 5
}

def part1(program):
    distance = 0
    current_coord = 0
    for next_coord in program:
        if next_coord <= current_coord:
            distance += 6 - current_coord + next_coord
        else:
            distance += abs(current_coord - next_coord)
        current_coord = next_coord
    return distance

if len(sys.argv) < 2:
    raise IndexError("filename is a required argument")
filename = sys.argv[1]
fp = open(filename, 'r')
program = [RAINBOW_MAP[l] for l in list(fp.read().strip())]
print(part1(program))
