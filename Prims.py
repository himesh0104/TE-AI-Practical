import heapq

def prims(graph):
    visited = set()
    #pq structure = [ ( weight,node, parent ) ]
    pq = [(0,'A','-1')]
    mst = []
    totalCost = 0
    while pq:
        weight,currNode,parent = heapq.heappop(pq)
        if currNode in visited:
            continue
        visited.add(currNode)
        totalCost = totalCost + weight
        if parent != '-1':
            mst.append((parent,currNode,weight))
        for node,w in graph[currNode]:
            if node not in visited:
                heapq.heappush(pq,(w,node,currNode))
    return mst,totalCost

graph = {
    'A':[('B',2),('C',3)],
    'B':[('A',2),('C',1),('D',4)],
    'C':[('A',3),('B',1),('D',5),('E',6)],
    'D':[('B',4),('C',5),('E',7)],
    'E':[('C',6),('D',7)]
}

mst,cost = prims(graph)

print("MST: ",mst)
print("Total Cost: ",cost)
