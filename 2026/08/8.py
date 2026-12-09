import sys
input_file = 'example.in'
# input_file = 'data.in'

with open(input_file, encoding='utf-8') as f:
    data = f.read().splitlines()

seed = data[0].split(':')[1]
seed = seed.strip()
start = data[1].split(':')[1]
start = int(start) - 1
length = data[2].split(':')[1]
length = int(length)

# print(seed)
# print(start)
# print(length)

text = seed
pos = 0
while len(text) < 2*(start+length):
    append = text[pos:2*pos+1]
    append = append[::-1]
    text += append
    # print(text)
    pos += 1

print(text)
print(len(text))
print('Part 1:', text[start:start+length])

print(text)

def get_nth(n:int):
    if n < len(seed):
        return seed[n]

big = 100_000_000_000_000
print(get_nth(1),'b')
print(get_nth(4),'e')
print(get_nth(5),'a')
# print(get_nth(start + big))
# print('Part 2:', text[start-1 - stripped_off:start+length-1 - stripped_off])
