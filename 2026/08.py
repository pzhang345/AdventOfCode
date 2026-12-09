from utils import run

def part1(input: str):
    lines = input.splitlines()
    seed = lines[0].split(" ")[-1]
    p = int(lines[1].split(" ")[-1])
    l = int(lines[2].split(" ")[-1])

    it = 0
    charlen = len(seed) + (it * (it + 1) // 2)
    start = None
    end = None
    while p + l >= charlen:
        if charlen >= p  and start is None:
            start = (it, it - (charlen - p))
        it += 1
        charlen = len(seed) + (it * (it + 1) // 2)

    if start is None:
        start = (it, it - (charlen - p))
    end = (it, it - (charlen - p - l))

    s = seed
    i = 0
    while len(s) < it * 2:
        s += s[i:i+i+1][::-1]
        i += 1

    ret = ""
    i = start[0]
    while i <= end[0]:
        frag = s[i:i+i][::-1]
        frag_s = start[1] if i == start[0] else 0
        frag_e = end[1] if i == end[0] else len(frag)
        ret += frag[frag_s:frag_e]
        i += 1
    return ret

def part2(input: str):
    lines = input.splitlines()
    seed = lines[0].split(" ")[-1]
    p = int(lines[1].split(" ")[-1]) + 100000000000000
    l = int(lines[2].split(" ")[-1])

    it = 0
    charlen = len(seed) + (it * (it + 1) // 2)
    start = None
    end = None
    while p + l >= charlen:
        if charlen >= p  and start is None:
            start = (it, it - (charlen - p))
        it += 1
        charlen = len(seed) + (it * (it + 1) // 2)

    if start is None:
        start = (it, it - (charlen - p))
    end = (it, it - (charlen - p - l))

    s = seed
    i = 0
    while len(s) < it * 2:
        s += s[i:i+i+1][::-1]
        i += 1

    ret = ""
    i = start[0]
    while i <= end[0]:
        frag = s[i:i+i][::-1]
        frag_s = start[1] if i == start[0] else 0
        frag_e = end[1] if i == end[0] else len(frag)
        ret += frag[frag_s:frag_e]
        i += 1
    return ret


run(8, part1, part2)