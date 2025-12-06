with open("../input/input5.txt") as f:
    idranges, ids = f.read().split("\n\n")

def get_merged():
    intervals = [[int(s), int(e) + 1] for s, e in map(lambda x: x.split("-"), idranges.split("\n"))]
    intervals.sort()
    merged = [intervals[0]]
    for s, e in intervals[1:]:
        # invariant: s >= ls. if s == ls, e > le
        ls, le = merged[-1]
        if le >= s:
            merged[-1][1] = max(e, le)
        else:
            merged.append([s, e])
    return merged

def part1(merged):
    i = 0
    ans = 0
    for ingred in sorted(map(int, ids.strip().split("\n"))):
        while i < len(merged) and ingred >= merged[i][1]:
            i += 1
        if i == len(merged):
            break
        if ingred >= merged[i][0]:
            ans += 1
    print(ans)

def part2(merged):
    ans = sum(b-a for a, b in merged)
    print(ans)

if __name__ == "__main__":
    _merged = get_merged()
    part1(_merged)
    part2(_merged)