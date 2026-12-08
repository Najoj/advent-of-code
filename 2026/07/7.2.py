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
        if loc in relative:
            relative[loc] += [(pos, rel)]
        else:
            relative[loc] = [(pos, rel)]
        if rel in relative:
            relative[rel] += [(pos, loc)]
        else:
            relative[rel] = [(pos, loc)]

    elif spaces == 5:  # D is between E and B
        loc = location.split(' ')[0]
        a = location.split(' ')[3]
        b = location.split(' ')[5]
        add_loc = True
        if a in between:
            if between[a] == (loc,b) or between[a] == (b,loc):
                pass
            elif between[a] == (loc,b) or between[a] == (b,loc):
                pass
            else:
                add_loc = True
        else:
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
            que_change = False
            for p in pos:
                xy = p[0]
                p = p[1]
                if p in at:
                    absolute = at[p]
                    absolute[0] += xy[0]
                    absolute[1] += xy[1]
                    if que[i] in at and absolute != at[que[i]]:
                        print(que[i], 'already in at:', at[que[i]])
                    at[que[i]] = absolute
                    changed = True
                    que_change = True
            if que_change:
                del relative[que[i]]

print('Part 1:', at['SHOVEL'])
if 'X' in at:
    print('Part 2:', at['X'])
