from queue import Queue

visited = set()

def bfs(graph,start):
    q = Queue()
    visited = set()
    q.put(start)
    visited.add(start)
    while (q.empty()== False):
        currNode = q.get()
        print(currNode,end=" ")
        for i in graph[currNode]:
            if i not in visited:
                visited.add(i)
                q.put(i)
                            


def dfs(graph,visited,node):
    if node not in visited:
        visited.add(node)
        print(node,end=" ")
    for i in graph[node]:
        dfs(graph,visited,i)

graph = {
    'A':['B','C'],
    'B':['D','E'],
    'C':['F'],
    'D':[],
    'E':['F'],
    'F':[]
}

bfs(graph,'A')
print(" ")
dfs(graph,visited,'A')