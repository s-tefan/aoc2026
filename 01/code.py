def partone(file):
    cd = dict()
    for line in file:
        id = int(line)
        if id in cd:
            cd[id] += 1
        else:
            cd[id] = 1
    scd = sorted(cd.items(), key = lambda x: x[1])
    return scd[-3][0]*scd[-2][0]*scd[-1][0]


def parttwo(file):
    return None

with open('input.txt') as f:
    print(partone(f))
    f.seek(0)
    print(parttwo(f))
