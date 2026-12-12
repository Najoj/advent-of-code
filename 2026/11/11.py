input_file = 'example.in'
input_file = 'data.in'
with open(input_file, 'r') as f:
    data = f.read().splitlines()

acc = 2026
for line in data:
    if 'if' in line:
        line += ' else acc'
    _, instruction = line.split('=')
    acc = eval(instruction)

print('Part 1:', acc)

# Part 2: run the program backwards from 2026, keeping every possible
# earlier value of acc as a list of inclusive ranges (lo, hi).
INF = float('inf')

def clip(lo, hi, low, high):
    lo, hi = max(lo, low), min(hi, high)
    return [(lo, hi)] if lo <= hi else []

ranges = [(2026, 2026)]
for line in reversed(data):
    expr, _, cond = line.split('=', 1)[1].partition(' if ')
    a, op, b = expr.split()
    new = []
    for lo, hi in ranges:
        # undo the arithmetic
        if a == 'acc':
            pre = (lo - int(b), hi - int(b))
        else:
            pre = (int(a) - hi, int(a) - lo)

        if not cond:
            new.append(pre)
            continue

        # either the if fired (pre), or it didn't (lo, hi)
        _, cmp, n = cond.split()
        n = int(n)
        if cmp == '>':
            new += clip(*pre, n + 1, INF) + clip(lo, hi, -INF, n)
        else:
            new += clip(*pre, -INF, n - 1) + clip(lo, hi, n, INF)

    # merge overlapping ranges so nothing is counted twice
    ranges = []
    for lo, hi in sorted(new):
        if ranges and lo <= ranges[-1][1] + 1:
            ranges[-1] = (ranges[-1][0], max(hi, ranges[-1][1]))
        else:
            ranges.append((lo, hi))

print('Part 2:', sum(hi - lo + 1 for lo, hi in ranges))
