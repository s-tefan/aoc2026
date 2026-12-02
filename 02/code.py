'''AoĆ 2026, Day 4'''

def partone(file):
    colors="roygbv"
    translate = {c:n for n, c in enumerate(colors)}
    line = file.readline().strip()
    pos = 0
    for k, c in enumerate(line):
        move = (translate[c]-pos-1)%6+1
        pos += move
    return pos

def parttwo(file):
    colors="roygbv"
    translate = {c:n for n, c in enumerate(colors)}
    line = file.readline().strip()
    pos = 0
    instr = [translate[c] for c in line]
    while instr:
        move = max([(k-pos-1)%6+1 for k in instr])
        instr.remove((move+pos)%6)
        pos += move
    return pos

with open('input.txt') as f:
    print(partone(f))
    f.seek(0)
    print(parttwo(f))
