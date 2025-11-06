def is_safe(board, row, col, n):
    """Check if placing a queen at (row, col) is safe"""
    # Check all previously placed queens
    for i in range(n):
        if board[i] != -1:  # If there's a queen in row i
            # Same column?
            if board[i] == col:
                return False
            # Same diagonal?
            if abs(board[i] - col) == abs(i - row):
                return False
    
    return True

def solve_nqueens(n, first_row, first_col):
    """
    Solve N-Queens with first queen at position (first_row, first_col)
    
    Args:
        n: Size of the board (n x n)
        first_row: Row position of first queen (0 to n-1)
        first_col: Column position of first queen (0 to n-1)
    
    Returns:
        List of all solutions
    """
    solutions = []
    board = [-1] * n  # board[i] = j means queen at row i, column j
    board[first_row] = first_col  # Place first queen
    
    def backtrack(row):
        # If all queens are placed, save solution
        if row == n:
            solutions.append(board[:])
            return
        
        # Skip the row where first queen is already placed
        if row == first_row:
            backtrack(row + 1)
            return
        
        # Try placing queen in each column
        for col in range(n):
            if is_safe(board, row, col, n):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1  # Backtrack
    
    backtrack(0)
    return solutions

def print_board(board, n):
    """Print the board in a visual format"""
    for row in range(n):
        line = ""
        for col in range(n):
            if board[row] == col:
                line += "Q "
            else:
                line += ". "
        print(line)
    print()



# Get input from user
n = int(input("Enter the size of the board (n): "))
first_row = int(input(f"Enter the row for first queen (0 to {n-1}): "))
first_col = int(input(f"Enter the column for first queen (0 to {n-1}): "))

# Validate input
if first_row < 0 or first_row >= n or first_col < 0 or first_col >= n:
    print("Invalid position! Row and column must be within board bounds.")
else:
    # Solve the puzzle
    print(f"\nFinding solutions for {n}-Queens with first queen at ({first_row}, {first_col})...\n")
    solutions = solve_nqueens(n, first_row, first_col)
    
    # Display results
    if solutions:
        print(f"Found {len(solutions)} solution(s):\n")
        for i, solution in enumerate(solutions, 1):
            print(f"Solution {i}:")
            print_board(solution, n)
    else:
        print("No solutions found with queen at this position.")

"""
Time complexity : O(n!)
Space complexity : O(n)
"""