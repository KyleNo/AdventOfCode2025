import copy

with open("../input/input4.txt") as f:
    grid = f.read().splitlines()
h = len(grid)
w = len(grid[0])

dirs = ((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1))

def in_range(i, j):
    return 0 <= i < h and 0 <= j < w

def neighbors(_grid, i, j):
    return sum(_grid[i+di][j+dj]=="@" for (di, dj) in dirs if in_range(i+di, j+dj))

def part1():
    ans = 0
    for i in range(h):
        for j in range(w):
            if grid[i][j] == "@":
                ans += (neighbors(grid, i, j) < 4)
    print(ans)

def part2():
    g = list(map(list, grid))
    removed = True
    total = 0
    while removed:
        removed = False
        ng = copy.deepcopy(g)
        for i in range(h):
            for j in range(w):
                if g[i][j] == "@" and neighbors(g, i, j) < 4:
                    removed = True
                    total += 1
                    ng[i][j] = "."
        g = ng
    print(total)

if __name__ == "__main__":
    part1()
    part2()