# x86 Code Generator
e = input()
l, r = e.split('=')
t = r.strip().split()

if '*' in t:
    i = t.index('*')
    print(f"MOV EAX, {t[i+1]}")
    print(f"MUL {t[i-1]}")
    if '+' in t:
        j = t.index('+')
        x = t[j-1] if t[j-1] != t[i-1] else t[j+1]
        print(f"ADD EAX, {x}")
    print(f"MOV {l.strip()}, EAX")

elif '+' in t:
    print(f"MOV EAX, {t[0]}")
    print(f"ADD EAX, {t[2]}")
    print(f"MOV {l.strip()}, EAX")

else:
    print(f"MOV {l.strip()}, {r.strip()}")