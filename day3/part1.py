import sys

def check_square(graph, line, posX, posY):
    square_count = 0
    graph_height = len(graph)
    line_len = len(line)
    for i in range(posX + 1, line_len):
        if line[i] == '#':
            delta = i - posX
            if graph_height <= posY + delta:
                continue
            if graph[posY + delta][posX] == '#' and graph[posY + delta][posX + delta] == '#':
                square_count += 1
    return square_count


def part1(graph):
    num_squares = 0
    for y, line in enumerate(graph):
        for x, char in enumerate(line):
            if char == '#':
                num_squares += check_square(graph, line, x, y)
    return num_squares

if len(sys.argv) < 2:
    raise IndexError("filename is a required argument")
filename = sys.argv[1]
fp = open(filename, 'r')
graph = [list(l.strip()) for l in fp.readlines()]
print(part1(graph))
