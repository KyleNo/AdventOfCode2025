with open("../input/input3.txt") as f:
    lines = f.read().splitlines()

def max_jolt_k(nums, i, k):
    if k == 1:
        return max(nums[i:])
    a = max(nums[i:-k+1])
    ai = nums.index(a, i)
    return 10**(k-1) * a + max_jolt_k(nums, ai+1, k-1)

def part1():
    tot = 0
    for line in lines:
        nums = list(map(int, line))
        tot += max_jolt_k(nums, 0, 2)
    print(tot)

def part2():
    tot = 0
    for line in lines:
        nums = list(map(int, line))
        r = max_jolt_k(nums, 0, 12)
        tot += r
    print(tot)

if __name__ == "__main__":
    part1()
    part2()