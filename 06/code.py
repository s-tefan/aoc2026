'''Advent of Code 2026 day 6'''

def read(file):
    g = dict()
    for line in file:
        a, b = line.strip().split('-')
        b_tuple = b.split(',')
        if a in g:
            g[a].update(b_tuple)
        else:
            g[a] = set(b_tuple)
        for bb in b_tuple:
            if bb in g:
                g[bb].add(a)
            else:
                g[bb] = {a}
    return(g)
            
def traverse(g):
    while len(g) > 1:
        #print(len(g))
        s = set(filter(lambda x: len(g[x]) >= 4, g))
        for x in set(g).difference(s):
            g.pop(x)
        for x in g:
            g[x] &= s
    return g

def coordinates(g):
    corners = set(filter(lambda x: len(g[x]) == 2, g))
    perimeter_set = set(filter(lambda x: len(g[x]) <= 3, g))
    #print(corners, perimeter_set)
    perimeter_list = []
    c = corners.pop()
    perimeter_list.append(c)
    a = set(g[c]).pop()
    while True:
        #print(a)
        perimeter_list.append(a)
        b = g[a] & (perimeter_set - set(perimeter_list))
        if not b:
            break
        a = b.pop()
    n = len(perimeter_list)//4
    coords = dict()
    at_coord = dict()
    for k in range(n):
        coords[perimeter_list[k]] = (0,k)
        coords[perimeter_list[n+k]] = (k,n)
        coords[perimeter_list[2*n+k]] = (n,n-k)
        coords[perimeter_list[3*n+k]] = (n-k,0)
        at_coord[(0,k)] = perimeter_list[k]
        at_coord[(k,n)] = perimeter_list[n+k]
        at_coord[(n,n-k)] = perimeter_list[2*n+k]
        at_coord[(n-k,0)] = perimeter_list[3*n+k]


    for m in range(1,n//2+1):
        for k in range(m,n-m):
            r,c = m, k
            at_coord[(r,c)] = (g[at_coord[(r-1,c)]] - set(coords)).pop()
            coords[at_coord[(r,c)]] = (r,c)
            r,c = k, n-m
            at_coord[(r,c)] = (g[at_coord[(r,c+1)]] - set(coords)).pop()
            coords[at_coord[(r,c)]] = (r,c)
            r,c = n-m, n-k
            at_coord[(r,c)] = (g[at_coord[(r+1,c)]] - set(coords)).pop()
            coords[at_coord[(r,c)]] = (r,c)
            r,c = n-k, m
            at_coord[(r,c)] = (g[at_coord[(r,c-1)]] - set(coords)).pop()
            coords[at_coord[(r,c)]] = (r,c)
    return(coords)


with open('input') as f:
    g = read(f)
    print(traverse(g))
    f.seek(0)
    g = read(f)
x, y = coordinates(g)['2026']
x1,y1 = coordinates(g)['1']
x2,y2 = coordinates(g)['2']
x3,y3 = coordinates(g)['3']
z1,w1 = 47,30
z2,w2 = 29,59
z3,w3 = 56,35

# Inga jämrans färdiga matrisrutiner...
d = x2*y3-x3*y2+x3*y1-x1*y3+x1*y2-x2*y1
a = [[y2-y3,x3-x2, x2*y3-x3*y2],
     [y3-y1,x1-x3,x3*y1-x1*y3],
     [y1-y2,x2-x1,x1*y2-x2*y1]]
b = [[a[0][0]*z1+a[1][0]*z2+a[2][0]*z3,
      a[0][1]*z1+a[1][1]*z2+a[2][1]*z3, 
      a[0][2]*z1+a[1][2]*z2+a[2][2]*z3],
     [a[0][0]*w1+a[1][0]*w2+a[2][0]*w3,
      a[0][1]*w1+a[1][1]*w2+a[2][1]*w3, 
      a[0][2]*w1+a[1][2]*w2+a[2][2]*w3],
     [a[0][0]+a[1][0]+a[2][0],
      a[0][1]+a[1][1]+a[2][1], 
      a[0][2]+a[1][2]+a[2][2]]]
z = (b[0][0]*x+b[0][1]*y+b[0][2])//d
w = (b[1][0]*x+b[1][1]*y+b[1][2])//d

print(f'{z},{w}')