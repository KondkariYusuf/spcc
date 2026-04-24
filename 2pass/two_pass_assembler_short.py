# Two-Pass Assembler
def load_mot(f):
    return {l.split()[0]: l.split()[1:] for l in open(f) if len(l.split()) == 4}

def load_pot(f):
    return {l.strip() for l in open(f)}

def pass1(f, mot, pot):
    lc, sym, inter = 0, {}, []
    for line in open(f):
        t = line.split()
        if not t: continue
        inter.append((lc, line.strip()))
        if t[0] == "START":
            lc = int(t[1]); continue
        if t[0] == "END": break
        if t[0] not in mot and t[0] not in pot:
            sym[t[0]] = lc
            t = t[1:]
        if t[0] in mot:
            lc += int(mot[t[0]][1])
        elif t[0] == "DC":
            lc += 4
        elif t[0] == "DS":
            lc += int(t[1].replace("F","")) * 4
    return sym, inter

def pass2(inter, mot):
    print("\nPASS 2 OUTPUT\n")
    for lc, line in inter:
        t = line.split()
        if t[0] in ("START","END"): continue
        if t[0] not in mot:
            t = t[1:]
        if t[0] in mot:
            print(f"{lc:04} {mot[t[0]][0]} {' '.join(t[1:])}")
        elif t[0] == "DC":
            print(f"{lc:04} DATA {t[1]}")
        elif t[0] == "DS":
            print(f"{lc:04} RESERVE {t[1]}")

mot = load_mot("mot.txt")
pot = load_pot("pot.txt")
sym, inter = pass1("input.txt", mot, pot)

print("\nPASS 1 OUTPUT\n")
for lc, line in inter:
    print(f"{lc:04} {line}")
    
print("\nSYMBOL TABLE\n")
for k,v in sym.items():
    print(k, "->", v)

pass2(inter, mot)