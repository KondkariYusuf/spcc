# Three Address Code Generator
def tac(exp):
    e = exp.split()
    t, c = [], 1

    for op in ['*','/','+','-']:
        i = 0
        while i < len(e):
            if e[i] == op:
                temp = f"t{c}"
                t.append(f"{temp} = {e[i-1]} {op} {e[i+1]}")
                e[i-1:i+2] = [temp]
                c += 1
                i = 0
            else:
                i += 1
    return t, e[0]

s = input()
l, r = s.split('=')
code, res = tac(r.strip())

for line in code:
    print(line)

print(f"{l.strip()} = {res}")