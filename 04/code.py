def grej(intext):
    for n in range(1, len(intext)+1):
        text = intext + '?'*((-len(intext))%n)
        instrs = [text[k:k+n] for k in range(0,len(text),n)]
        apa = [{instr[i] for instr in instrs} for i in range(len(instrs[0]))]
        if all(len(s.difference({'?'})) <= 1 for s in apa):
            return n


with open("input") as f:
    s = 0
    st = ''    
    for line in f:
        s += grej(line.strip()) # type: ignore
        st += line.strip()
    print(s)
    print(grej(st))
