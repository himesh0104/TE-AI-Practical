import heapq
graph = {
    'A' : {'B':1,'C':3},
    'B' : {'D':1,'E':4},
    'C' : {'F':2},
    'D' : {'F':1},
    'E' : {'F':1},
    'F' : {}
}

heuristic = {
    'A':6,
    'B':4,
    'C':4,
    'D':2,
    'E':2,
    'F':0       
}

def reconstruct_path(came_from,current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    return path[::-1]

def a_start(graph,start,goal,heuristic):
    # priority qeueue structure [ {f_score , node} ]
    pq = []
    heapq.heappush(pq,( 0 + heuristic[start], start))
    came_from  = {}
    g_score = {}

    # starting g_score for each node is set to infinity
    for node in graph:
        g_score[node] = float('inf')
    g_score[start] = 0

    while pq:
        currNode = heapq.heappop(pq)[1]

        if currNode==goal:
            # if goal reached create the path
            return reconstruct_path(came_from,currNode)
        for node,weight in graph[currNode].items():
            # calcualte g for each node 
            new_g = g_score[currNode]+weight
            
            if new_g<g_score[node]:
                came_from[node] = currNode
                g_score[node] = new_g
                f_score= new_g + heuristic[node]
                heapq.heappush(pq,(f_score,node))
    return None

print("Shortest Path: ", a_start(graph,'A','F',heuristic))