from utils import run
from collections import deque

def part1(input: str):
    def do_action(inp, instr):
        if instr[0] == "*":
            return inp * int(instr[1:])
        elif instr[0] == "/":
            return inp // int(instr[1:])
        elif "->" in instr:
            r, l = instr.split("->")
            return int(str(inp).replace(r, l))
        elif instr == "oct":
            return int(oct(inp)[2:])
        elif instr == "bksp":
            return inp // 10
        else:
            return inp * 10 ** len(instr)  + int(instr)

    def rec(inp, d, instrs):
        s = set()
        for instr in instrs:
            new_inp = do_action(inp, instr)
            s.add(new_inp)
            if d > 1:
                s |= rec(new_inp, d - 1, instrs)
        return s
        
    instrs = [i[1:-1] for i in input.split(" ")]
    return sum(rec(0, 3, instrs))

def part2(input: str):
    def do_action(inp, instr):
        if instr[0] == "*":
            return inp * int(instr[1:])
        elif instr[0] == "/":
            return inp // int(instr[1:])
        elif "->" in instr:
            r, l = instr.split("->")
            return int(str(inp).replace(r, l))
        elif instr == "oct":
            return int(oct(inp)[2:])
        elif instr == "bksp":
            return inp // 10
        else:
            return inp * 10 ** len(instr)  + int(instr)


    instrs = [i[1:-1] for i in input.split(" ")]
    s = set()
    q = deque([0])
    while q:
        v = q.popleft()
        for instr in instrs:
            new_inp = do_action(v, instr)
            if new_inp > 9999:
                continue

            if new_inp not in s:
                q.append(new_inp)
            s.add(new_inp)

    return sum(s)


run(5, part1, part2)