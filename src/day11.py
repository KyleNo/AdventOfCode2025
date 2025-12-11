from collections import defaultdict

with open("../input/input11.txt") as f:
    lines = f.read().splitlines()

def get_adj():
    adj = defaultdict(list)
    for line in lines:
        key, outs = line.strip().split(": ")
        adj[key] = outs.split()
    return adj

memo = {}
def count_paths(adj, cur):
    if cur == "out":
        return 1
    if cur not in memo:
        memo[cur] = sum(count_paths(adj, nxt) for nxt in adj[cur])
    return memo[cur]

def part1():
    adj = get_adj()
    memo.clear()
    ans = count_paths(adj, "you")
    print(ans)

def count_special_paths(adj, cur, dac, fft):
    if cur == "out" and dac and fft:
        return 1
    elif cur == "out":
        return 0
    key = (cur, dac, fft)
    if key not in memo:
        memo[key] = sum(count_special_paths(adj, nxt, dac or nxt == "dac", fft or nxt == "fft") for nxt in adj[cur])
    return memo[key]

def part2():
    adj = get_adj()
    memo.clear()
    ans = count_special_paths(adj, "svr", False, False)
    print(ans)

if __name__ == "__main__":
    part1()
    part2()