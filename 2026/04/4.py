import re
input_file = 'example.in'
input_file = 'example2.in'
input_file = 'data.in'
with open(input_file, 'r') as f:
    data = f.read().splitlines()

def test_length(l: int, bc: str) -> bool:
    # Group the letters of barcado based in position
    grps = {g: '' for g in range(l)}

    for i in range(len(bc)):
        grp = i % l
        grps[grp] += bc[i]
    # Only allow for unique values in each group. Remove wildcard ?.
    for perm in grps.values():
        perm = perm.replace('?', '')
        if len(set(perm)) > 1:
            return False
    return True


def check(bc: str):
    # Number of groupings
    nof_splits = 0
    works = False
    while not works:
        nof_splits += 1
        works = test_length(nof_splits, bc)
    return nof_splits

# Where 1 is always the answer
re_questionmarks = re.compile(r'^\?+$')
re_oneletter     = re.compile(r'^\?*([^\?])(\?*\1*)*$')

instructions = 0
barcode_pt2 = ''
for barcode in data:
    barcode_pt2 += barcode
    if re_questionmarks.fullmatch(barcode):
        instructions += 1
    elif re_oneletter.fullmatch(barcode):
        instructions += 1
    else:
        instructions += check(barcode)

print("Part 1:", instructions)

# print(barcode_pt2)
print("Part 2:", check(barcode_pt2))

