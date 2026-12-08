import re

input_file = 'example.in'
input_file = 'data.in'
input_file = 'ordered.in'

with open(input_file, encoding='utf-8') as f:
    data = f.read().splitlines()

at = dict()
relative = dict()
between = dict()

for location in data:
    spaces = location.count(' ')
    if spaces == 3:  # A is at x,y
        loc = location.split(' ')[0]
        pos = location.split(' ')[-1].split(',')
        pos[0] = int(pos[0])
        pos[1] = int(pos[1])
        at[loc] = pos

    elif spaces == 4:  # B is x,y from A
        loc = location.split(' ')[0]
        pos = location.split(' ')[2].split(',')
        pos[0] = int(pos[0])
        pos[1] = int(pos[1])
        rel = location.split(' ')[-1]
        relative[loc] = (pos, rel)
        # relative[rel] = ([-pos[0], -pos[1]], loc)

    elif spaces == 5:  # D is between E and B
        loc = location.split(' ')[0]
        a = location.split(' ')[3]
        b = location.split(' ')[5]
        between[loc] = (a, b)

while 'SHOVEL' not in at:
    print(len(at), end='\r')
    changed = False
    while not changed:
        # D is between E and B
        que = list(between.keys())
        for i in range(len(que)):
            pos = between[que[i]]
            a = pos[0]
            b = pos[1]
            if a in at and b in at:
                a_at = at[a]
                b_at = at[b]
                pos_at = [int((a_at[0] + b_at[0])/2),
                          int((a_at[1] + b_at[1])/2)]
                at[que[i]] = pos_at
                del between[que[i]]
                changed = True
        # B is x,y from A
        que = list(relative.keys())
        for i in range(len(que)):
            pos = relative[que[i]]
            xy = pos[0]
            pos = pos[1]
            if pos in at:
                absolute = at[pos]
                absolute[0] += xy[0]
                absolute[1] += xy[1]
                at[que[i]] = absolute
                del relative[que[i]]
                changed = True

print('Part 1:', at['SHOVEL'])

while 'X' not in at:
    print(len(at), end='\r')
    changed = False
    while not changed:
        # B is x,y from A
        que = list(relative.keys())
        for i in range(len(que)):
            pos = relative[que[i]]
            xy = pos[0]
            pos = pos[1]
            if pos in at:
                absolute = at[pos]
                absolute[0] += xy[0]
                absolute[1] += xy[1]
                at[que[i]] = absolute
                del relative[que[i]]
                changed = True
        # D is between E and B
        que = list(between.keys())
        for i in range(len(que)):
            pos = between[que[i]]
            a = pos[0]
            b = pos[1]
            if a in at and b in at:
                a_at = at[a]
                b_at = at[b]
                pos_at = [int((a_at[0] + b_at[0])/2),
                          int((a_at[1] + b_at[1])/2)]
                at[que[i]] = pos_at
                del between[que[i]]
                changed = True
print('Part 2:', at['X'])
