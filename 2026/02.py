with open("2.in") as f:
    program = f.read().strip()


m = { c: i for i, c in enumerate("roygbv") }

def p1(program):
    dist = 0
    cur = "r"
    for c in program:
        jump = m[c]-m[cur]
        if jump <= 0:
            jump += 6
        dist += jump
        cur = c
    return dist

for p in ("roygbv", "vbgyor", "vvvvvv"):
    print(p, p1(p))

print(p1(program))

order = { c: i for i, c in enumerate("oygbvr") }
newp = sorted(program, key=lambda s: order[s], reverse=True)

for p in ("vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"):
    np = sorted(p, key=lambda s: order[s], reverse=True)
    print(p, "".join(np), p1(np))

print(p1(newp))
