def readmap(file):
    s = []
    for y, line in enumerate(file):
        for x, c in enumerate(line.strip()):
            if c == '#':
                s.append((x,y))
    return s

def partone(data):
    count = 0
    for k, tree in enumerate(data):
        for othertree in data[k+1:]:
            if othertree[0] - tree[0] == othertree[1] - tree[1]:
                if (othertree[0],tree[1]) in data[k+1:] and (tree[0],othertree[1]) in data:
                    count += 1
    return count

def parttwo(data):
    count = 0
    for k, tree in enumerate(data):
        for othertree in data[k+1:]:
            x0, y0 = tree
            x1, y1 = othertree
            if (x0+y1-y0, y0+x0-x1) in data \
            and (x1+y1-y0, y1+x0-x1) in data:
                count += 1
    return count//2    

with open('input.txt') as f:
    data = readmap(f)
    print(partone(data))
    print(parttwo(data))
