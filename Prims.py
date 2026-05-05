import heapq


def prims(graph, start):
    visited = set()
    priority_queue = [(0, start, None)]
    mst = []
    total_cost = 0

    while priority_queue and len(visited) < len(graph):
        weight, current_node, parent = heapq.heappop(priority_queue)

        if current_node in visited:
            continue

        visited.add(current_node)
        total_cost += weight

        if parent is not None:
            mst.append((parent, current_node, weight))

        for node, edge_weight in graph[current_node]:
            if node not in visited:
                heapq.heappush(priority_queue, (edge_weight, node, current_node))

    if len(visited) != len(graph):
        raise ValueError("Graph is disconnected, MST cannot include all vertices.")

    return mst, total_cost


if __name__ == "__main__":
    graph = {
        "A": [("B", 2), ("C", 3)],
        "B": [("A", 2), ("C", 1), ("D", 4)],
        "C": [("A", 3), ("B", 1), ("D", 5), ("E", 6)],
        "D": [("B", 4), ("C", 5), ("E", 7)],
        "E": [("C", 6), ("D", 7)],
    }

    mst, cost = prims(graph, "A")
    print("Prim's MST:", mst)
    print("Total cost:", cost)
