from utils import run

def part1(input: str):
    val = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    t = 0
    l = "r"
    for i in input:
        if l is not None and val[i] <= val[l]:
            t += 1
        l = i
    
    return t * 6 + val[l]

def part2(input: str):
    return (len(input) - 1) * 6 + 1

run(2, part1, part2)