from utils import run

def part1(input: str):
    input = input.splitlines()
    dict = {}
    for i in input:
        dict[i] = dict.get(i, 0) + 1

    top = sorted(map(lambda kv: (kv[1], kv[0]), dict.items()), key=lambda x: x[0], reverse=True)
    return int(top[0][1]) * int(top[1][1]) * int(top[2][1])



def part2(input: str):
    input = input.splitlines()
    dict = {}
    for i in input:
        dict[i] = dict.get(i, 0) + 1

    top = sorted(map(lambda kv: (kv[1], kv[0]), dict.items()), key=lambda x: x[0])
    return int(top[0][1]) * int(top[1][1]) * int(top[2][1])


run(1, part1, part2)