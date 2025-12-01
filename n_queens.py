def print_solution(board, n):
    for i in range(n):
        for j in range(n):
            print("D" if board[i][j] == 1 else "-", end=" ")
        print()
    print("-" * (2 * n))

def is_safe(board, row, col, n):
    for i in range(row):
        if board[i][col] == 1:
            return False
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False
    for i, j in zip(range(row, -1, -1), range(col, n)):
        if board[i][j] == 1:
            return False
    return True

def solve_nqueens_util(board, row, n):
    if row == n:
        print_solution(board, n)
        return True
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1
            if solve_nqueens_util(board, row + 1, n):
                return True
            board[row][col] = 0
    return False

def solve_nqueens(n):
    board = [[0] * n for _ in range(n)]
    if not solve_nqueens_util(board, 0, n):
        print("No solution exists.")

n = int(input("Enter number of drones: "))
solve_nqueens(n)
