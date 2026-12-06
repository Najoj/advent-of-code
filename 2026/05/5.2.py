import re

input_file = 'example.in'
input_file = 'data.in'
with open(input_file, 'r') as f:
    data = f.read().splitlines()

instructions = data[0] # only one line
instructions = instructions.split(' ')

re_replace = re.compile(r'([0-9])->([0-9])')

def calc(value, instruction):
    instruction = instruction[1:-1]  # remove [] 
    
    if instruction[0] == '*':
        num = int(instruction[1:])
        ival = int(value)
        ival *= num
        new_value = str(ival)

    elif instruction[0] == '/':
        num = int(instruction[1:])
        ival = int(value)
        ival /= num
        ival = int(ival)
        new_value = str(ival)

    elif '->' in instruction:
        match = re_replace.fullmatch(instruction)
        frm = match[1]
        _to  = match[2]
        new_value = value.replace(frm, _to)

    elif instruction == 'oct':
        new_value = oct(int(value))
        new_value = new_value[2:]  # remove inital 0o

    elif instruction == 'bksp':
        new_value = value[:-1]
        if not new_value:
            new_value = '0'
    else:
        # only a digit
        if value == '0':
            new_value = instruction
        else:
            new_value = value + instruction
    # Check length of new_value
    if len(new_value) <= 4:
        value = new_value
    return value

calculated = {'0'}
plen = 0
while len(calculated) != plen:
    plen = len(calculated)
    new = set()
    for val in calculated:
        for ins in instructions:
            v = calc(val, ins)
            new.add(v)
    calculated |= new
    

# print(calculated)
print(sum([int(i) for i in calculated]))

