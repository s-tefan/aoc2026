def partone(file):
    return None

def parttwo(file):
    return None

with open('input.txt') as f:
    print(partone(f))
    f.seek(0)
    print(parttwo(f))
