import re
from math import inf
from z3 import *

with open("../input/input10.txt") as f:
    lines = f.read().splitlines()

def get_machines():
    machines = []
    for line in lines:
        light = list(map(lambda x: 1 if x=="#" else 0, re.findall(r"\[([.#]*)]", line)[0]))
        wire = re.findall(r"\((\S+)\)", line)
        wire = list(map(lambda x: list(map(int, x.split(","))), wire))
        jolt = list(map(int, re.findall(r"\{(\S+)}", line)[0].split(",")))
        machines.append((light, wire, jolt))
    return machines

def bits_to_num(bits):
    return sum(1 << bit for bit in bits)

def part1():
    ans = 0
    machines = get_machines()
    for light, wire, jolt in machines:
        b = 0
        for l in light[::-1]:
            b <<= 1
            b += l
        choices = list(map(bits_to_num, wire))
        best = inf
        for i in range(1 << len(choices)):
            on = i.bit_count()
            res = 0
            j = 0
            while i:
                if i&1:
                    res ^= choices[j]
                j += 1
                i >>= 1
            if res == b:
                best = min(best, on)
        ans += best
    print(ans)

def part2():
    ans = 0
    machines = get_machines()
    for _, wire, jolt in machines:
        opt = Optimize()
        syms = [Int(chr(65+i)) for i in range(len(wire))]
        for sym in syms:
            opt.add(sym >= 0)
        for i, j in enumerate(jolt):
            opt.add(sum(syms[k] for k in range(len(syms)) if i in wire[k]) == j)
        opt.minimize(sum(syms))
        if opt.check() == sat:
            m = opt.model()
            ans += int(str(m.eval(sum(syms))))
        else:
            print("womp womp")
    print(ans)


if __name__ == "__main__":
    part1()
    part2()