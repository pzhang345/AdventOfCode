from utils import run

def part1(input: str):
    g = input.splitlines()
    c = 0
    for y1,yv1 in enumerate(g):
        for x1, xv1 in enumerate(yv1):
            if xv1 == ".":
                continue

            for s in range(1, min(len(g) - y1, len(g[0]) - x1)):
                if g[y1 + s][x1 + s] == "#" and g[y1][x1 + s] == "#" and g[y1 + s][x1] == "#":
                    c += 1

    return c


def part2(input: str):
    g = input.splitlines()
    c = 0
    for y1 in range(len(g)):
        for x1 in range(len(g[y1])):
            if g[y1][x1] == ".":
                continue

            for y2 in range(y1, len(g)):
                for x2 in range(x1 + 1, len(g[y2])):
                    if g[y2][x2] == "." or (y2 == y1 and x2 == x1):
                        continue

                    dy = y2 - y1
                    dx = x2 - x1

                    y3 = y1 - dx
                    x3 = x1 + dy

                    y4 = y2 - dx
                    x4 = x2 + dy

                    if 0 <= y3 < len(g) and 0 <= x3 < len(g[y3]) and 0 <= y4 < len(g) and 0 <= x4 < len(g[y4]):
                        if g[y3][x3] == "#" and g[y4][x4] == "#":
                            c += 1

    return c
            



run(3, part1, part2)