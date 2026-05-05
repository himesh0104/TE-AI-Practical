def print_board(solution):
    n = len(solution)

    for row in range(n):
        line = []
        for col in range(n):
            line.append("Q" if solution[col] == row else ".")
        print(" ".join(line))


def solve_n_queens(n):
    solutions = []
    solution = [-1] * n
    row_used = [False] * n
    slash_diagonal = [False] * (2 * n - 1)
    backslash_diagonal = [False] * (2 * n - 1)

    def can_place(row, col):
        return not (
            row_used[row]
            or slash_diagonal[row + col]
            or backslash_diagonal[row - col + n - 1]
        )

    def place_queen(row, col, value):
        row_used[row] = value
        slash_diagonal[row + col] = value
        backslash_diagonal[row - col + n - 1] = value
        solution[col] = row if value else -1

    def branch_and_bound(col):
        if col == n:
            solutions.append(solution.copy())
            return

        for row in range(n):
            if can_place(row, col):
                place_queen(row, col, True)
                branch_and_bound(col + 1)
                place_queen(row, col, False)

    branch_and_bound(0)
    return solutions


if __name__ == "__main__":
    n = 4
    solutions = solve_n_queens(n)

    print(f"Total solutions for {n}-Queens:", len(solutions))
    if solutions:
        print("One valid board arrangement:")
        print_board(solutions[0])
