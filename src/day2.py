with open("../input/input2.txt") as f:
    lines = f.read().split(",")

def part1():
    ans = 0
    for line in lines:
        l, r = map(int, line.split("-"))
        for i in range(l, r+1):
            s = str(i)
            if len(s) % 2 == 0 and s[:len(s)//2] == s[len(s)//2:]:
                ans += i
    print(ans)

def repeats(s):
    l = len(s)
    for k in range(2, l+1):
        if s == k*s[:l//k]:
            return True
    return False

def part2():
    ans = 0
    for line in lines:
        l, r = map(int, line.split("-"))
        for i in range(l, r + 1):
            s = str(i)
            if repeats(s):
                ans += i
    print(ans)

if __name__ == "__main__":
    part1()
    part2()