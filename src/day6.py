from functools import reduce
from operator import add, mul

with open("../input/input6.txt") as f:
    lines = f.read().strip().splitlines()

ops = {
    '+': add,
    '*': mul
}

def part1():
    bottom = lines[-1].split()
    ans = [0 if o == "+" else 1 for o in bottom]
    for line in lines[:-1]:
        for i, n in enumerate(map(int, line.split())):
            ans[i] = ops[bottom[i]](ans[i], n)
    print(sum(ans))

def part2():
    bottom = lines[-1]
    last_op = None
    n = len(lines) - 1
    nums = []
    ans = 0
    longest = max(len(line) for line in lines)
    bottom += " " * (longest - len(bottom) + 1)
    for c, o in enumerate(bottom):
        if o in ops:
            if last_op is not None:
                ans += reduce(ops[last_op], nums)
            last_op = o
            nums = []
        if c+1 == len(bottom) or bottom[c+1] in ops:
            continue
        num = 0
        for r in range(n):
            if c >= len(lines[r]):
                continue
            ch = lines[r][c]
            if ch == " ":
                continue
            num = 10 * num + int(ch)
        nums.append(num)
    ans += reduce(ops[last_op], nums)
    print(ans)


if __name__ == "__main__":
    part1()
    part2()