with open("../input/input1.txt") as f:
    lines = f.read().splitlines()

def part1():
    point = 50
    count = 0
    for line in lines:
        sign = 2 * (line[0] == 'R') - 1
        amount = int(line[1:])
        point += amount * sign
        point %= 100
        count += not point
    print(count)

def part2():
    point = 50
    count = 0
    for line in lines:
        old_point = point
        sign = 2 * (line[0] == 'R') - 1
        amount = int(line[1:])
        count += amount // 100
        point += (amount % 100) * sign
        count += (point <= 0 or point > 99) and old_point != 0
        point %= 100
    print(count)

if __name__ == "__main__":
    part1()
    part2()