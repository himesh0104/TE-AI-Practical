from collections import deque


def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    traversal = []

    while queue:
        current = queue.popleft()
        traversal.append(current)

        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    return traversal


def dfs_recursive(graph, node, visited, traversal):
    visited.add(node)
    traversal.append(node)

    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs_recursive(graph, neighbour, visited, traversal)


def complete_dfs(graph):
    visited = set()
    traversal = []

    for node in graph:
        if node not in visited:
            dfs_recursive(graph, node, visited, traversal)

    return traversal


if __name__ == "__main__":
    # Undirected graph used for BFS and recursive DFS traversal.
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }

    print("BFS traversal from A:", bfs(graph, "A"))
    print("Recursive DFS traversal:", complete_dfs(graph))
