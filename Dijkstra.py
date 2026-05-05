import heapq

# doesnot work for negative number

def dikstra(graph,start):
    distance = {}
    for i in graph:
        distance[i]=float('inf')
    distance[start] = 0
    pq = [(0,start)]

    while pq:
        currDist,currNode = heapq.heappop(pq)
        if currDist > distance[currNode]:
            continue
        for node,weight in graph[currNode]:
            new_dist = currDist + weight
            if new_dist<distance[node]:
                distance[node] = new_dist
                heapq.heappush(pq,(new_dist,node))
    return distance

graph = {
    'A':[('B',1),('C',4)],
    'B':[('A',1),('C',2),('D',5)],
    'C':[('A',4),('B',2),('D',1)],
    'D':[('B',5),('C',1)]
}
print('Shortest distance: ', dikstra(graph,'A'))

