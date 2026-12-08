from collections import defaultdict, deque

input_file = 'example.in'
# input_file = 'data.in'

nodes = defaultdict(set)

with open(input_file, encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        frm_text, to_text = line.split('-', 1)
        frm = int(frm_text)

        # make list bi-directional
        for to_text_item in to_text.split(','):
            to = int(to_text_item)
            nodes[frm].add(to)
            nodes[to].add(frm)

corners = [node for node, neighbours in nodes.items() if len(neighbours) == 2]
print('Corners:', corners)

# BFS from each corner
distances = []

for corner in corners:
    distance = {corner: 0}
    queue = deque([corner])

    while queue:
        node = queue.popleft()

        for neighbour in nodes[node]:
            if neighbour not in distance:
                distance[neighbour] = distance[node] + 1
                queue.append(neighbour)

    distances.append(distance)

# nodes reachable from the corners
common = set(distances[0])
for distance in distances[1:]:
    common.intersection_update(distance)

center = min(
    common,
    key=lambda node: max(distance[node] for distance in distances)
)
print('Part 1:', center)

# corner coordinates
coordinates = {}
if 'data' in input_file:
    coordinates[1] = ('is',(47,30))
    coordinates[2] = ('is',(29,59))
    coordinates[3] = ('is',(56,35))
else:
    coordinates[1] = ('is',(11,20))
    coordinates[2] = ('is',(10,22))
    coordinates[3] = ('is',(12,20))

if 'data' in input_file:
    print('Part 2:', coordinates[2026])
# else:
    # print('Part 2:', coordinates[7])

