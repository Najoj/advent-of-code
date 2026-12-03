# input_file = 'example1.in'
# input_file = 'example2.in'
# input_file = 'example3.in'
# input_file = 'example4.in'
input_file = 'example5.in'
input_file = 'example6.in'
input_file = 'example7.in'
input_file = 'example8.in'
input_file = 'data.in'
with open(input_file, 'r') as f:
    data = f.readline()

pattern = 'roygbv'

def distance(start, data) -> int:
    distance = 0
    for s in data:
        if s.strip():
            print("'" + s + "'")
            idx = pattern.index(s)
            print(idx)
            if idx <= start:
                distance += len(pattern)
            distance += (idx - start)
            print(distance)
            start = idx
    return distance

print('Part 1:', distance(0, data))

sp = pattern[0]
start = pattern.index(sp)
rearranged_data = sp * data.count(sp)
print(rearranged_data)
for c in reversed(pattern[1:]):
    rearranged_data += c * data.count(c)
    print(rearranged_data)

print('Part 2:', distance(0, rearranged_data))

