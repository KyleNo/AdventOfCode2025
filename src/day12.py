with open("../input/input12.txt") as f:
    lines = f.read().strip().split("\n\n")

def get_input():
    shapes = lines[:-1]
    boards = lines[-1].split("\n")
    shapes = [shape.split("\n")[1:] for shape in shapes]
    for i in range(len(shapes)):
        shapes[i] = tuple(tuple(map(lambda x: x=="#", row)) for row in shapes[i])
    boards = [board.split(": ") for board in boards]
    dims = [tuple(map(int, dim.split("x"))) for dim in map(lambda x: x[0], boards)]
    counts = [tuple(map(int, board[1].split())) for board in boards]
    return shapes, list(zip(dims, counts))

def is_possible(shapes, dims, counts):
    h, w = dims
    return sum(sum(sum(row) for row in shape) * count for shape, count in zip(shapes, counts)) <= h * w

def part1():
    shapes, boards = get_input()
    ans = sum(is_possible(shapes, dims, counts) for dims, counts in boards)
    print(ans)

def part2():
    pass

if __name__ == "__main__":
    part1()
    part2()