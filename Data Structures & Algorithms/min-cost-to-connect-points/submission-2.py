from itertools import combinations


class DisjointSet:
    class Node:
        def __init__(self):
            self.parent = None
            self.rank = 0

        def root(self):
            p = self.parent
            if p:
                return p.root()
            return self

    def __init__(self, iterable):
        self._nodes = {c: DisjointSet.Node() for c in iterable}

    def union(self, a, b):
        n = self._nodes[a].root()
        m = self._nodes[b].root()

        if n is m:
            return

        # attach the shorter tree under the taller one
        if n.rank > m.rank:
            n, m = m, n
        n.parent = m

        # height only grows when both trees were equally tall
        if n.rank == m.rank:
            m.rank += 1

    def find(self, a):
        n = self._nodes[a]
        return n.root()


def cost(points):
    edges = sorted(calc_edges(points))
    completed = set()
    cost = 0

    ds = DisjointSet(tuple(p) for p in points)

    for weight, p1, p2 in edges:
        if ds.find(p1) != ds.find(p2):
            ds.union(p1, p2)
            cost += weight

    return cost


def calc_edges(points):
    for pair in combinations(points, 2):
        (xi, yi), (xj, yj) = pair
        distance = abs(xi - xj) + abs(yi - yj)
        yield distance, (xi, yi), (xj, yj)


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        return cost(points)
