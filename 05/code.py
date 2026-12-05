'''Advent of Code 2026 day 5'''

def operate(n: int, press: str):
    if press.isnumeric():
        return int(str(n)+press)
    elif press[0] == '*': return n * int(press[1:])
    elif press[0] == '/': return n // int(press[1:])
    elif press[1:3] == '->': return int(str(n).replace(press[0], press[3]))
    elif press == 'oct': return int(oct(n)[2:])
    elif press == 'bksp': return n // 10


def do_button(n, button):
    return operate(n, button[1:-1])


with open("input") as f:
    buttons = f.readline().strip().split()
one = {do_button(0, button) for button in buttons}
two = {do_button(n, button) for button in buttons for n in one}
three =  {do_button(n, button) for button in buttons for n in two}
s = sum(one|two|three)
print(s)
vals = {0}
while True:
    new = {(lambda x : 0 if x > 9999 else x)(do_button(n, button)) \
            for button in buttons for n in vals}
    if new.issubset(vals):
        break
    vals.update(new)
print(sum(vals))
