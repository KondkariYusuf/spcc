# Two Pass Macroprocessor
MNT, MDT = {}, []

def pass1():
    lines = [l.strip() for l in open("input_macro.txt")]
    i = 0
    while i < len(lines):
        if lines[i] == "MACRO":
            i += 1
            parts = lines[i].split()
            name, params = parts[0], parts[1:]
            MNT[name] = len(MDT)
            MDT.append(lines[i])
            i += 1
            while lines[i] != "MEND":
                line = lines[i]
                for j, p in enumerate(params):
                    line = line.replace(p, f"#{j}")
                MDT.append(line)
                i += 1
            MDT.append("MEND")
        i += 1

def pass2():
    lines = [l.strip() for l in open("input_macro.txt")]
    out, i = [], 0
    while i < len(lines):
        if lines[i] == "MACRO":
            while lines[i] != "MEND":
                i += 1
            i += 1
            continue
        parts = lines[i].split()
        if parts and parts[0] in MNT:
            idx = MNT[parts[0]] + 1
            args = parts[1:]
            while MDT[idx] != "MEND":
                line = MDT[idx]
                for j, a in enumerate(args):
                    line = line.replace(f"#{j}", a)
                out.append(line)
                idx += 1
        else:
            out.append(lines[i])
        i += 1

    print("\nMNT:\n", MNT)
    print("\nMDT:\n")
    for i,l in enumerate(MDT):
        print(i,":",l)

    print("\nOUTPUT:\n")
    for l in out:
        print(l)

pass1()
pass2()