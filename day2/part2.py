import sys
import part1

RAINBOW_MAP = {
    'r': 0,
    'o': 1,
    'y': 2, 
    'g': 3,
    'b': 4,
    'v': 5
}

def part2(program):
    distance = 0
    coord_counts = {}
    for coord in program:
        coord_counts[coord] = coord_counts.get(coord, 0) + 1
    maximized_program = []
    total_coords = sum(coord_counts.values())
    current_coord = 0
    while total_coords > 0:
        furthest_coord = current_coord
        while coord_counts.get(furthest_coord, 0) == 0:
            furthest_coord = (furthest_coord - 1) % 6
        coord_counts[furthest_coord] -= 1
        maximized_program.append(furthest_coord)
        total_coords -= 1
        current_coord = furthest_coord
    distance += part1.part1(maximized_program)
    return distance

if len(sys.argv) < 2:
    raise IndexError("filename is a required argument")
filename = sys.argv[1]
fp = open(filename, 'r')
program = [RAINBOW_MAP[l] for l in list(fp.read().strip())]
print(part2(program))
