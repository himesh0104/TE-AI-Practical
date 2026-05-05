class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, vertex):
        if self.parent[vertex] != vertex:
            self.parent[vertex] = self.find(self.parent[vertex])
        return self.parent[vertex]
    
    def union(self, first, second):
        root_first = self.find(first)
        root_second = self.find(second)

        if root_first == root_second:
            return False

        if self.rank[root_first] < self.rank[root_second]:
            self.parent[root_first] = root_second
        elif self.rank[root_first] > self.rank[root_second]:
            self.parent[root_second] = root_first
        else:
            self.parent[root_second] = root_first
            self.rank[root_first] += 1

        return True


def kruskal(edges, vertices):
    edges.sort()
    disjoint_set = UnionFind(vertices)
    mst = []
    total_cost = 0

    for weight, source, destination in edges:
        if disjoint_set.union(source, destination):
            mst.append((source, destination, weight))
            total_cost += weight

    return mst, total_cost


if __name__ == "__main__":
    # Edge format: (weight, source, destination)
    edges = [
        (10, 0, 1),
        (6, 0, 2),
        (5, 0, 3),
        (15, 1, 3),
        (4, 2, 3),
    ]

    mst, cost = kruskal(edges, 4)
    print("Kruskal MST:", mst)
    print("Total cost:", cost)
