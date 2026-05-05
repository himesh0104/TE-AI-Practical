import heapq

# Dijkstra's algorithm is greedy and does not work with negative edge weights.


def dijkstra(graph, start):
    distance = {node: float("inf") for node in graph}
    parent = {node: None for node in graph}
    distance[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        curr_dist, curr_node = heapq.heappop(priority_queue)

        if curr_dist > distance[curr_node]:
            continue

        for node, weight in graph[curr_node]:
            new_dist = curr_dist + weight

            if new_dist < distance[node]:
                distance[node] = new_dist
                parent[node] = curr_node
                heapq.heappush(priority_queue, (new_dist, node))

    return distance, parent


def build_path(parent, target):
    path = []

    while target is not None:
        path.append(target)
        target = parent[target]

    return path[::-1]


if __name__ == "__main__":
    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("A", 1), ("C", 2), ("D", 5)],
        "C": [("A", 4), ("B", 2), ("D", 1)],
        "D": [("B", 5), ("C", 1)],
    }

    distances, parents = dijkstra(graph, "A")
    print("Shortest distances from A:", distances)
    print("Shortest path A to D:", build_path(parents, "D"))

