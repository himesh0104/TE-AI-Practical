import heapq


def manhattan_distance(cell, goal):
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])


def get_neighbours(cell, grid):
    row, col = cell
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for row_step, col_step in directions:
        next_row = row + row_step
        next_col = col + col_step

        if 0 <= next_row < len(grid) and 0 <= next_col < len(grid[0]):
            if grid[next_row][next_col] == 0:
                yield (next_row, next_col)


def reconstruct_path(came_from, current):
    path = [current]

    while current in came_from:
        current = came_from[current]
        path.append(current)

    return path[::-1]


def a_star(grid, start, goal):
    open_list = []
    heapq.heappush(open_list, (manhattan_distance(start, goal), 0, start))

    came_from = {}
    g_score = {start: 0}
    closed_list = set()

    while open_list:
        _, current_cost, current = heapq.heappop(open_list)

        if current in closed_list:
            continue

        if current == goal:
            return reconstruct_path(came_from, current), current_cost

        closed_list.add(current)

        for neighbour in get_neighbours(current, grid):
            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbour, float("inf")):
                came_from[neighbour] = current
                g_score[neighbour] = tentative_g
                f_score = tentative_g + manhattan_distance(neighbour, goal)
                heapq.heappush(open_list, (f_score, tentative_g, neighbour))

    return None, float("inf")


def print_grid(grid, path, start, goal):
    path_cells = set(path or [])

    for row in range(len(grid)):
        line = []
        for col in range(len(grid[row])):
            cell = (row, col)
            if cell == start:
                line.append("S")
            elif cell == goal:
                line.append("G")
            elif cell in path_cells:
                line.append("*")
            elif grid[row][col] == 1:
                line.append("#")
            else:
                line.append(".")
        print(" ".join(line))


if __name__ == "__main__":
    # 0 = free cell, 1 = obstacle. This matches a game/map path-finding problem.
    grid = [
        [0, 0, 0, 0, 0],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 1, 0],
        [0, 1, 1, 0, 0],
        [0, 0, 0, 0, 0],
    ]

    start = (0, 0)
    goal = (4, 4)
    path, cost = a_star(grid, start, goal)

    print("A* shortest path:", path)
    print("Path cost:", cost)
    print_grid(grid, path, start, goal)
