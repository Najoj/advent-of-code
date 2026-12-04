input_file = 'example1.in'
input_file = 'example2.in'
# input_file = 'example5.in'
# input_file = 'example30.in'
input_file = 'data.in'
with open(input_file, 'r') as f:
    data = f.readlines()
# print(data)

def get(x: int, y: int) -> str:
    return data[y][x]

rows = len(data)
cols = len(data[0]) - 1  # -1 to remove \n

# print(cols, rows)

sq_count = 0
for xi in range(cols):
    for yi in range(rows):
        if('.' == get(xi,yi)):
            continue 
        for delta in range(1, min(cols-xi,rows-yi)):
            xp = xi + delta
            yp = yi + delta
            is_square = True  # get(xi,yi) == '#' is already known
            is_square &= get(xp,yi) == '#'
            is_square &= get(xi,yp) == '#'
            is_square &= get(xp,yp) == '#'
            if is_square:
                sq_count += 1

print("Part 1:", sq_count)
