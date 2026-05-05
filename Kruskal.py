class UnionFind:
    def __init__(self,n):
        self.parent = []
        for i in range(n):
            self.parent.append(i)

    def find(self,u):
        temp = u
        if self.parent[u]!=u:
            temp = self.find(self.parent[u])
        return temp
    
    def union(self,u,v):
        root_u = self.find(u)
        root_v = self.find(v)
        if root_u!=root_v:
            self.parent[root_v] = root_u
            return True
        return False


def kruskal(edges,n):
    edges.sort()
    ds = UnionFind(n)
    mst = []
    totalCost = 0

    for w,u,v in edges:
        if ds.union(u,v):
            totalCost+=w
            mst.append((u,v,w))
    return mst,totalCost

# edges structure = [ ( weight, u, v ) ]
edges = [
    (1,0,1),
    (4,2,3),
    (2,1,2),
    (3,0,2)
]
n = 4
mst,cost = kruskal(edges,n)
print("MST: ",mst)
print("Total Cost: ",cost)