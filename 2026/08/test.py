import os
import sys

input_file = 'example.in'
input_file = 'data.in'
output_file = 'data.out'

if os.path.exists(output_file):
    os.remove(output_file)

with open(input_file, encoding='ascii') as f:
    data = f.read().splitlines()

seed = data[0].split(':')[1]
seed = seed.strip()
start = data[1].split(':')[1]
start = int(start) - 1
length = data[2].split(':')[1]
length = int(length)

text = seed
with open(output_file, 'w', encoding='ascii') as f:
    f.write(seed)

start += 100_000_000_000_000

flen = len(seed)

read_pos = 0
write_pos = len(seed)
while write_pos + len(seed) < start+length:
    with open(output_file, 'r', encoding='ascii') as f:
        f.seek(read_pos, 0)
        append = ''
        for i in range(read_pos, 2*read_pos+1):
            append += f.read(1)
    # reverse
    append = append[::-1] 
    with open(output_file, 'a', encoding='ascii') as f:
        f.seek(write_pos, 0)
        text = f.write(append)
    read_pos += 1
    write_pos += len(append)

    # print(append)

with open(output_file, 'r', encoding='ascii') as f:
    f.seek(start, 0)
    text = f.read()
print('Part 2:', text[:length])
