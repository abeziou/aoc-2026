import sys

def part2(ids):
    id_map = {}
    for i in ids:
        id_map[i] = id_map.get(i, 0) + 1

    sorted_ids = [t[0] for t in sorted(id_map.items(), key=lambda item: item[1])]
    result = 1
    for id in sorted_ids[:3]:
        result *= id
    return result

if len(sys.argv) < 2:
    raise IndexError("filename is a required argument")
filename = sys.argv[1]
fp = open(filename, 'r')
ids = [int(i.strip()) for i in fp.readlines()]
print(part2(ids))
