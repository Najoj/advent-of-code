input_file = 'example.in'
# input_file = 'example.tiny.in'
# input_file = 'example.larger.in'
# input_file = 'data.in'

with open(input_file, encoding='utf-8') as f:
    data = f.read().splitlines()

for i in range(len(data)):
    data[i] = list(data[i])


# time table
tt =  {'|': 2,
       '-': 3,
       'F': 5,
       '7': 7,
       'L': 11,
       'J': 13}

time = 0

def print_time(letter: str, x: int, y: int):
    assert letter in tt
    return tt[letter] * (1 + x + y*1000)


print('\n'.join(''.join(x) for x in data))

h,w = len(data)-1, len(data[0])-1

# Start by finding corners (F 7 J L)
for y in range(1, h):
    for x in range(1, w):
        cube = [[data[y-1][x-1], data[y-1][x+0], data[y-1][x+1]],
                [data[y+0][x-1], data[y+0][x+0], data[y+0][x+1]],
                [data[y+1][x-1], data[y+1][x+0], data[y+1][x+1]]]
        print()
        print('\n'.join(''.join(x) for x in cube))

print('')
print('\n'.join(''.join(x) for x in data))
