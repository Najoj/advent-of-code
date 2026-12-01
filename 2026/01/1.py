input_file = 'example.in'
input_file = 'data.in'
with open(input_file, 'r') as f:
    data = f.readlines()

# Collect data and count occurrances
count = {}
for line in data:
    line = line.strip()
    if line not in count:
        count[line] = 1
    else:
        count[line] += 1
# Sort by occurance, from most to least common
sorted_count = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))

# Part 1 - Product of the three most comon values
prod = 1
for v in list(sorted_count.keys())[:3]:
    prod *= int(v)
print('Part 1:', prod)

# Part 2 - Product of the three leastcomon values
prod = 1
for v in list(sorted_count.keys())[-3:]:
    prod *= int(v)
print('Part 2:', prod)
