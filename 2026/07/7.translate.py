# an idea to translate the input 

input_file = 'ordered.in'

with open(input_file, encoding='utf-8') as f:
    data = f.read().splitlines()

translation = dict()

at = list()        # the 'at' ones are unique
between = dict()   # the is between ones can be translated
relative = list()  # the ones relative can be translated

for location in data:
    spaces = location.count(' ')
    if spaces == 3:  # A is at x,y
        at.append(location)

        loc = location.split(' ')[0]
        # pos = location.split(' ')[-1].split(',')
        # pos[0] = int(pos[0])
        # pos[1] = int(pos[1])
        # at[loc] = pos

        assert loc not in translation
        translation[loc] = loc

    elif spaces == 4:  # B is x,y from A
        # "B is x,y from A" is the same as
        # "A is -x,-y from B"
        relative.append(location)

        loc = location.split(' ')[0]
        pos = location.split(' ')[2].split(',')

        pos[0] = int(pos[0])
        pos[1] = int(pos[1])
        rel = location.split(' ')[-1]
        second_location = '{} is between {}{},{}{} from {}'.format(
                rel,
                '-' if pos[0] < 0 else '+', pos[0],
                '-' if pos[1] < 0 else '+', pos[1],
                loc)
        relative.append(second_location)

    elif spaces == 5:  # D is between E and B
        loc = location.split(' ')[0]
        a = location.split(' ')[3]
        b = location.split(' ')[5]
        if loc in between:
            between[loc] += [(a, b)]
        else:
            between[loc] = [(a, b)]

for bw in between:
    if len(between[bw]):
        print(bw, ':', between[bw])

