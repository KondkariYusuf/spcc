# Operator Precedence Parser
p = {
    'id': {'+':'>','*':'>','$':'>'},
    '+': {'id':'<','+':'>','*':'<','$':'>'},
    '*': {'id':'<','+':'>','*':'>','$':'>'},
    '$': {'id':'<','+':'<','*':'<','$':'>'}
}

s = ['$']
inp = input().split() + ['$']
i = 0

print("STACK\tINPUT\tACTION")

while True:
    top = s[-1]
    cur = inp[i]
    print(" ".join(s), "\t", " ".join(inp[i:]), "\t", end="")

    if top == '$' and cur == '$':
        print("ACCEPT")
        break

    r = p.get(top, {}).get(cur)

    if r == '<':
        s.append(cur)
        i += 1
        print("SHIFT")
    elif r == '>':
        s.pop()
        print("REDUCE")
    else:
        print("ERROR")
        break