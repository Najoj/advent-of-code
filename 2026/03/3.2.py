input_file = 'example21.in'
input_file = 'example25.in'
input_file = 'example26.in'
input_file = 'example2196.in'
# input_file = 'example.in'
input_file = 'data.in'
with open(input_file, 'r') as f:
    data = f.readlines()

def get(x: int, y: int) -> str:
    try:
        return data[y][x]
    except IndexError:
        return '.'

rows = len(data)
cols = len(data[0]) - 1  # -1 to remove \n

# print(cols, rows)

trees = []
for yi in range(rows):
    for xi in range(cols):
        if get(xi, yi) == '#':
            trees.append((xi,yi))

counted_squares = []
for x1,y1 in trees:
    # find next tree to the right
    for x2,y2 in trees:

        if (x1 == x2 and y1 == y2) or x2 < x1 or y2 < y1:
            continue
        xd = (x2-x1) % cols
        yd = (y2-y1) % rows
        
        # (x1,y1) and (x2,y2) make up a line. Check for two other trees
        x3 = (x1 - yd) % cols
        y3 = (y1 + xd) % rows
        x4 = (x2 - yd) % cols
        y4 = (y2 + xd) % rows

        if (x3,y3) in [(x1,y1), (x2,y2)]:
            continue
        if (x4,y4) in [(x1,y1), (x2,y2)]:
            continue

        is_square = (x1-x2)**2 + (y1-y2)**2 == (x1-x3)**2 + (y1-y3)**2
        is_square &= (x1-x2)**2 + (y1-y2)**2 == (x2-x4)**2 + (y2-y4)**2
        is_square &= (x3,y3) in trees and (x4,y4) in trees

        square_set = {(x1,y1), (x2,y2), (x3,y3), (x4,y4)}
        if is_square and square_set not in counted_squares:
            # print([(x1,y1),(x2,y2),(x3,y3),(x4,y4)])
            counted_squares.append(square_set)

print("Part 2:", len(counted_squares))

