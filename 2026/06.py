from collections import deque
from utils import run

def part1(input: str):
    grid = {}
    for line in input.splitlines():
        p1, ps = line.split("-")
        ps = ps.split(",")

        if p1 not in grid:
            grid[p1] = set()

        for p2 in ps:
            if p2 not in grid:
                grid[p2] = set()
            
            grid[p2].add(p1)
            grid[p1].add(p2)

    all = set(grid.keys())
    rem = set()

    q = deque()
    for k,v in grid.items():
        if len(v) < 4:
            q.append(k)
            rem.add(k)

    while len(all) > 1:
        p = q.popleft()
        all.remove(p)

        for n in grid[p]:
            if n in rem:
                continue
            q.append(n)
            rem.add(n)
        
    return all.pop()

def part2(input: str):
    pt1 = 47,30
    pt2 = 29,59
    pt3 = 56,35
    t = "2026"

    # pt1 = 11,20
    # pt2 = 10,22
    # pt3 = 12,20
    # t = "7"

    graph = {}
    for line in input.splitlines():
        p1, ps = line.split("-")
        ps = ps.split(",")

        if p1 not in graph:
            graph[p1] = set()

        for p2 in ps:
            if p2 not in graph:
                graph[p2] = set()
            
            graph[p2].add(p1)
            graph[p1].add(p2)

    corner = [k for k,v in graph.items() if len(v) == 2][0]
    s = int(len(graph) ** 0.5)


    grid = [[None] * s for i in range(s)]
    grid[0][0] = corner

    q = deque([(0, 1), (1, 0)])
    used = set([corner])
    added = set([(0, 0), (0, 1), (1, 0)])
    pos = {corner: (0, 0)}
    while q:
        x, y = q.popleft()

        up = grid[x-1][y] if x > 0 else None
        left = grid[x][y-1] if y > 0 else None

        if up is not None and left is not None:
            grid[x][y] = (graph[up].intersection(graph[left]) - used).pop()
        elif up is not None:
            grid[x][y] = (graph[up] - used).pop()
        elif left is not None:
            grid[x][y] = (graph[left] - used).pop()
        
        pos[grid[x][y]] = (x, y)
        used.add(grid[x][y])

        for dx, dy in [(1, 0), (0, 1)]:
            if 0 <= x + dx < s and 0 <= y + dy < s and (x + dx, y + dy) not in added:
                q.append((x + dx, y + dy))
                added.add((x + dx, y + dy))

    def sub(p1, p2):
        return (p1[0] - p2[0],p1[1] - p2[1])
    
    dif = [
        (sub(pos["1"], pos["2"]), sub(pt1, pt2)),
        (sub(pos["1"], pos["3"]), sub(pt1, pt3)),
        (sub(pos["2"], pos["3"]), sub(pt2, pt3))
    ]

    rot = set([
        ((0, 1), (1, 1)),
        ((1, 0), (-1, 1)),
        ((0, 1), (-1, -1)),
        ((1, 0) , (1, -1)),
        ((0, 1), (-1, 1)),
        ((1, 0), (1, 1)),
        ((0, 1), (1, -1)),
        ((1, 0), (-1, -1))
    ])

    for i in dif:
        for r in list(rot):
            (xr, yr), (xs, ys) = r
            ptrans = (i[0][xr] * xs, i[0][yr] * ys)
            if i[1] != ptrans:
                rot.remove(r)

    dift = sub(pos[t], pos["1"])
    (xr, yr), (xs, ys) = rot.pop()
    ttrans = (dift[xr] * xs, dift[yr] * ys)
    return str(ttrans[0] + pt1[0]) + "," + str(ttrans[1] + pt1[1])

run(6, part1, part2)