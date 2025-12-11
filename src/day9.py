with open("../input/input9.txt") as f:
    lines = f.read().splitlines()

points = list(map(tuple, (map(int, line.split(",")) for line in lines)))

dirs = ((1, 0), (0, 1), (-1, 0), (0, -1))

def part1():
    ans = 0
    for i, (x1, y1) in enumerate(points):
        for x2, y2 in points[i+1:]:
            ans = max(ans, (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1))
    print(ans)

def compress(ps):
    pmap = {ps[0]: 0}
    for i in range(1, len(ps)):
        prev = ps[i-1]
        cur = ps[i]
        pmap[cur] = pmap[prev] + 1 + (cur - prev > 1)
    return pmap

def print_grid(xmap, ymap, valid, corners):
    for i in range(max(ymap.values())+1):
        row = ""
        for j in range(max(xmap.values())+1):
            if (j, i) in valid:
                if (j, i) in corners:
                    row += "#"
                else:
                    row += "X"
            else:
                row += "."
        print(row)

def flood(start, valid):
    stack = [start]
    while stack:
        x, y = stack.pop()
        for dx, dy in dirs:
            xx, yy = x+dx, y+dy
            if (xx, yy) not in valid:
                valid.add((xx, yy))
                stack.append((xx, yy))

def is_rect_valid(rect, valid):
    x1, x2, y1, y2 = rect
    x1, x2 = sorted([x1, x2])
    y1, y2 = sorted([y1, y2])
    for x in range(x1, x2 + 1):
        for y in range(y1, y2 + 1):
            if (x, y) not in valid:
                return False
    return True

def part2():
    xs = sorted({x for x, y in points})
    ys = sorted({y for x, y in points})
    xmap = compress(xs)
    ymap = compress(ys)
    valid = set()
    px, py = points[-1]
    corners = set()
    segs = set()
    for x, y in points:
        x1 = xmap[px]
        y1 = ymap[py]
        x2 = xmap[x]
        y2 = ymap[y]
        corners.add((x2, y2))
        segs.add(tuple(sorted([x1, x2]) + sorted([y1, y2])))
        right = x2 > x1
        down = y2 > y1
        xr = range(x1, x2 + 1) if right else range(x2, x1 + 1)
        yr = range(y1, y2 + 1) if down else range(y2, y1 + 1)
        for xx in xr:
            for yy in yr:
                valid.add((xx, yy))
        px, py = x, y

    inner = None
    for x1, x2, y1, y2 in sorted(segs):
        if abs(y1 - y2) > 1:
            inner = (x1 + 1, (y1 + y2) // 2)
            break
    flood(inner, valid)

    rects = [((abs(x2 - x1) + 1) * (abs(y2 - y1) + 1), (xmap[x1], xmap[x2], ymap[y1], ymap[y2])) for i, (x1, y1) in enumerate(points) for x2, y2 in points[i+1:]]
    rects.sort(reverse=True)
    for size, rect in rects:
        if is_rect_valid(rect, valid):
            print(size)
            break

    # print_grid(xmap, ymap, valid, corners)


if __name__ == "__main__":
    part1()
    part2()