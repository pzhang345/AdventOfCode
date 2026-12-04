from utils import run

def part1(input: str):
    t = 0
    for code in input.splitlines():
        for s in range(1, len(code) + 1):
            mask = [None] * s
            for j in range(0, len(code), s):
                b = True
                for k in range(s):
                    if j + k >= len(code):
                        break
                    
                    if code[j + k] == "?":
                        continue
    
                    if mask[k] is None:
                        mask[k] = code[j + k]
                    elif mask[k] != code[j + k]:
                        b = False
                        break

                if not b:
                    break
            
            if b == True:
                t += s
                break
    return t

def part2(input: str):
    t = 0
    code = input.replace("\n", "")
    for s in range(1, len(code) + 1):
        mask = [None] * s
        for j in range(0, len(code), s):
            b = True
            for k in range(s):
                if j + k >= len(code):
                    break
                
                if code[j + k] == "?":
                    continue

                if mask[k] is None:
                    mask[k] = code[j + k]
                elif mask[k] != code[j + k]:
                    b = False
                    break

            if not b:
                break
        
        if b == True:
            t += s
            break
    return t

run(4, part1, part2)