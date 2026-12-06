import re

input_file = 'example.in'
input_file = 'data.in'
with open(input_file, 'r') as f:
    data = f.read().splitlines()

instructions = data[0] # only one line
instructions = instructions.split(' ')

re_replace = re.compile(r'([0-9])->([0-9])')

def calc(data):
    value = '0'
    for instruction in data.split(' '):
        instruction = instruction[1:-1]  # remove [] 
        
        if instruction[0] == '*':
            num = int(instruction[1:])
            ival = int(value)
            ival *= num
            value = str(ival)

        elif instruction[0] == '/':
            num = int(instruction[1:])
            ival = int(value)
            ival /= num
            ival = int(ival)
            value = str(ival)

        elif '->' in instruction:
            match = re_replace.fullmatch(instruction)
            frm = match[1]
            _to  = match[2]
            value = value.replace(frm, _to)

        elif instruction == 'oct':
            value = oct(int(value))
            value = value[2:]  # remove inital 0o

        elif instruction == 'bksp':
            value = value[:-1]
            if not value:
                value = '0'
        else:
            # only a digit
            if value == '0':
                value = instruction
            else:
                value += instruction
    # endfor
    return value

calculated = {}
for a in instructions:
    v = calc(a)
    if v in calculated:
        calculated[v].append(a)
    else:
        calculated[v] = [a]

    for b in instructions:
        indata = ' '.join([a,b])
        v = calc(indata)
        if v in calculated:
            calculated[v].append(indata)
        else:
            calculated[v] = [indata]

        for c in instructions:
            indata = ' '.join([a,b,c])
            v = calc(indata)
            if v in calculated:
                calculated[v].append(indata)
            else:
                calculated[v] = [indata]

# print(calculated)
print(sum([int(i) for i in calculated.keys()]))

