LAND = "1"
WATER = "0"
ADJACENT = [(0, 1), (0, -1), (1, 0), (-1, 0)]


def num_islands(grid: list[list[str]]) -> int:
    lands: set[tuple[int, int]] = set()
    for i, row in enumerate(grid):
        for j, val in enumerate(row):
            if val == LAND:
                lands.add((i, j))

    ds = DisjointSet(lands)

    def _adjacent(p):
        for di, dj in ADJACENT:
            i = p[0] + di
            j = p[1] + dj
            if 0 <= i < len(grid) and 0 <= j < len(grid[0]) and grid[i][j] == LAND:
                yield i, j

    for point in lands:
        for adj_point in _adjacent(point):
            ds.union(point, adj_point)

    return ds.connected_components()


class DisjointSet:
    class Node:
        def __init__(self):
            self.parent = None
            self.rank = 0

        def root(self):
            if self.parent is None:
                return self
            self.parent = self.parent.root()  # path compression
            return self.parent

        def union(self, other):
            a, b = self.root(), other.root()
            if a is b:
                return  # already in the same set

            if a.rank < b.rank:
                a, b = b, a
            b.parent = a
            if a.rank == b.rank:
                a.rank += 1

    def __init__(self, iterable):
        self._nodes = {obj: DisjointSet.Node() for obj in iterable}

    def union(self, a, b):
        n = self._nodes[a]
        m = self._nodes[b]
        n.union(m)

    def connected_components(self):
        return len(set(n.root() for n in self._nodes.values()))


class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        return num_islands(grid)
