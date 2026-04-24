# Lexical Analyzer
k = {'int','float','if','else','while','return'}
o = {'+','-','*','/','=','==','<','>'}
s = {'(',')','{','}',';',','}

text = ""
while True:
    l = input()
    if l.upper() == "END": break
    text += l + "\n"

tokens = []

for line in text.split("\n"):
    for ch in s:
        line = line.replace(ch, f" {ch} ")
    for w in line.split():
        if w in k:
            tokens.append((w,"Keyword"))
        elif w in o:
            tokens.append((w,"Operator"))
        elif w in s:
            tokens.append((w,"Separator"))
        elif w.replace('.','',1).isdigit():
            tokens.append((w,"Literal"))
        else:
            tokens.append((w,"Identifier"))

for t in tokens:
    print(t[0],"\t",t[1])