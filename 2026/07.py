from utils import run
from z3 import Solver, Real

def part1(input: str):
    d = {}
    tar = "SHOVEL"
    for line in input.splitlines():
        t = line.split(" ")
        n = t[0]

        if "," in t[-1]:
            c = t[-1].split(",")
            d[n] = (0, (int(c[0]), int(c[1])), ())
        elif "," in t[2]:
            c = t[2].split(",")
            d[n] = (1, (int(c[0]), int(c[1])), (t[-1],))
        else:
            d[n] = (2, (), (t[-3], t[-1]))
    v = {}
    s = [tar]
    while s:
        n = s[-1]
        i = d[n]
        if n in v:
            continue

        b = True
        for t in i[2]:
            if t not in v:
                s.append(t)
                b = False

        if b:
            if i[0] == 0:
                v[n] = i[1]
            elif i[0] == 1:
                dep = i[2][0]
                v[n] = (v[dep][0] + i[1][0], v[dep][1] + i[1][1])
            else:
                dep1, dep2 = i[2]
                v[n] = ((v[dep1][0] + v[dep2][0])//2, (v[dep1][1] + v[dep2][1])//2)
            s.pop()
    
    return str(v[tar][0]) + "," + str(v[tar][1])

def part2(input: str):
    solverX = Solver()
    solverY = Solver()

    def make_var(d, n):
        if n not in d:
            d[n] = Real(n)
        return d[n]

    d = {}
    tar = make_var(d, "X")
    for line in input.splitlines():
        t = line.split(" ")
        n = make_var(d, t[0])

        if "," in t[-1]:
            c = t[-1].split(",")
            solverX.add(n == int(c[0]))
            solverY.add(n == int(c[1]))
        elif "," in t[2]:
            c = t[2].split(",")
            o = make_var(d, t[-1])
            solverX.add(n == o + int(c[0]))
            solverY.add(n == o + int(c[1]))
        elif "between" in t:
            o1 = make_var(d, t[-3])
            o2 = make_var(d, t[-1])
            solverX.add(n == (o1 + o2) / 2)
            solverY.add(n == (o1 + o2) / 2)

    solverX.check()
    solverY.check()
    mx = solverX.model()
    my = solverY.model()

    return str(mx.eval(tar)) + "," + str(my.eval(tar))

run(7, part1, part2)