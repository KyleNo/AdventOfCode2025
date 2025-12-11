with open("../input/input7.txt") as f:
    lines = f.read().splitlines()

ch_to_val = {
    ".": 0,
    "^": -1,
    "S": 1,
}

def get_grid():
    grid = []
    for line in lines:
        row = [ch_to_val[ch] for ch in line]
        grid.append(row)
    return grid

def part1():
    grid = get_grid()
    h = len(grid)
    w = len(grid[0])
    splits = 0
    for i in range(1, h):
        for j in range(w):
            if grid[i][j] == 0 and grid[i-1][j] == 1:
                grid[i][j] = 1
            elif grid[i][j] == -1 and grid[i-1][j] == 1:
                grid[i][j-1] = 1
                grid[i][j+1] = 1
                splits += 1
    print(splits)

def part2():
    grid = get_grid()
    h = len(grid)
    w = len(grid[0])
    for i in range(1, h):
        for j in range(w):
            if grid[i][j] >= 0 and grid[i-1][j] >= 1:
                grid[i][j] += grid[i-1][j]
            elif grid[i][j] == -1 and grid[i-1][j] >= 1:
                grid[i][j-1] += grid[i-1][j]
                grid[i][j+1] += grid[i-1][j]
    print(sum(grid[-1]))

if __name__ == "__main__":
    part1()
    part2()