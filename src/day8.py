from typing import List
from operator import mul
from heapq import heapify, heappop, nlargest
from functools import reduce

_test = False

if _test:
    path = "../input/input8a.txt"
    k = 10
else:
    path = "../input/input8.txt"
    k = 1000

with open(path) as f:
    lines = f.read().splitlines()

class Box:
    def __init__(self, i, pos):
        self.id = i
        self.parent_id = i
        self.pos = tuple(map(int, pos))
        self.size = 1

    def dist2(self, other):
        return sum((x-y)*(x-y) for x, y in zip(self.pos, other.pos))

    def __repr__(self):
        return f"Box({self.id}, {self.pos})"

    def __eq__(self, other):
        return self.id == other.id

def find(boxes: List[Box], x: Box) -> int:
    if x.parent_id != x.id:
        x.parent_id = find(boxes, boxes[x.parent_id])
    return x.parent_id

def union(boxes: List[Box], x: Box, y: Box) -> None:
    x = boxes[find(boxes, x)]
    y = boxes[find(boxes, y)]

    if x == y:
        return

    if x.size < y.size:
        x, y = y, x

    y.parent_id = x.id
    x.size += y.size

def get_boxes():
    boxes = []
    for i, line in enumerate(lines):
        pos = line.strip().split(",")
        boxes.append(Box(i, pos))
    return boxes

def get_dist_heap(boxes):
    dists = []
    n = len(boxes)
    for i in range(n - 1):
        for j in range(i + 1, n):
            dists.append((boxes[i].dist2(boxes[j]), i, j))
    heapify(dists)
    return dists

def part1():
    boxes = get_boxes()
    dists = get_dist_heap(boxes)
    for _ in range(k):
        _, i, j = heappop(dists)
        union(boxes, boxes[i], boxes[j])

    roots = {find(boxes, box) for box in boxes}
    component_sizes = [boxes[root].size for root in roots]
    ans = reduce(mul, nlargest(3, component_sizes))
    print(ans)

def part2():
    boxes = get_boxes()
    n = len(boxes)
    dists = get_dist_heap(boxes)
    while dists:
        _, i, j = heappop(dists)
        union(boxes, boxes[i], boxes[j])
        if boxes[find(boxes, boxes[i])].size == n:
            print(boxes[i].pos[0] * boxes[j].pos[0])
            break

if __name__ == "__main__":
    part1()
    part2()