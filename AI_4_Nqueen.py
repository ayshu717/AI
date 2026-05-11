# ---------------- BACKTRACKING ---------------- #

backtracking_count = 0

def isSafe_Backtracking(board, row, col, n):

    # Check column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper left diagonal
    i = row
    j = col

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper right diagonal
    i = row
    j = col

    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve_Backtracking(board, row, n):

    global backtracking_count

    if row == n:
        backtracking_count += 1

        print(f"\nBacktracking Solution {backtracking_count}:\n")

        for i in range(n):
            for j in range(n):
                print(board[i][j], end=" ")
            print()

        return

    for col in range(n):

        if isSafe_Backtracking(board, row, col, n):

            board[row][col] = 1

            solve_Backtracking(board, row + 1, n)

            # Backtrack
            board[row][col] = 0


# ---------------- BRANCH AND BOUND ---------------- #

branch_bound_count = 0

def solve_BranchBound(board, row, n, columns, diag1, diag2):

    global branch_bound_count

    if row == n:
        branch_bound_count += 1

        print(f"\nBranch and Bound Solution {branch_bound_count}:\n")

        for i in range(n):
            for j in range(n):
                print(board[i][j], end=" ")
            print()

        return

    for col in range(n):

        # Bounding condition
        if columns[col] or diag1[row - col + n - 1] or diag2[row + col]:
            continue

        # Place queen
        board[row][col] = 1
        columns[col] = True
        diag1[row - col + n - 1] = True
        diag2[row + col] = True

        solve_BranchBound(board, row + 1, n, columns, diag1, diag2)

        # Backtrack
        board[row][col] = 0
        columns[col] = False
        diag1[row - col + n - 1] = False
        diag2[row + col] = False


# ---------------- MAIN FUNCTION ---------------- #

def main():

    n = int(input("Enter number of Queens: "))

    # -------- Backtracking -------- #
    print("\n========== USING BACKTRACKING ==========")

    board1 = [[0 for i in range(n)] for j in range(n)]

    solve_Backtracking(board1, 0, n)

    print("\nTotal Solutions using Backtracking =", backtracking_count)

    # -------- Branch and Bound -------- #
    print("\n========== USING BRANCH AND BOUND ==========")

    board2 = [[0 for i in range(n)] for j in range(n)]

    columns = [False] * n
    diag1 = [False] * (2 * n - 1)
    diag2 = [False] * (2 * n - 1)

    solve_BranchBound(board2, 0, n, columns, diag1, diag2)

    print("\nTotal Solutions using Branch and Bound =", branch_bound_count)


if __name__ == "__main__":
    main()




###########################################################################

# # ---------------- BACKTRACKING ---------------- #

# # Global variable to count total solutions
# backtracking_count = 0


# # Function to check whether queen placement is safe
# def isSafe_Backtracking(board, row, col, n):

#     # Check same column

#     # Traverse previous rows
#     for i in range(row):

#         # If queen already exists in same column
#         if board[i][col] == 1:

#             return False


#     # Check upper left diagonal

#     i = row
#     j = col

#     # Move diagonally upward left
#     while i >= 0 and j >= 0:

#         # If queen found
#         if board[i][j] == 1:

#             return False

#         # Move upward left
#         i -= 1
#         j -= 1


#     # Check upper right diagonal

#     i = row
#     j = col

#     # Move diagonally upward right
#     while i >= 0 and j < n:

#         # If queen found
#         if board[i][j] == 1:

#             return False

#         # Move upward right
#         i -= 1
#         j += 1


#     # Safe position found
#     return True



# # Backtracking recursive function
# def solve_Backtracking(board, row, n):

#     # Access global solution counter
#     global backtracking_count


#     # Base condition
#     # All queens placed successfully
#     if row == n:

#         # Increase solution count
#         backtracking_count += 1

#         print(f"\nBacktracking Solution {backtracking_count}:\n")

#         # Print solution board
#         for i in range(n):

#             for j in range(n):

#                 print(board[i][j], end=" ")

#             print()

#         return


#     # Try placing queen in every column
#     for col in range(n):

#         # Check safe placement
#         if isSafe_Backtracking(board, row, col, n):

#             # Place queen
#             board[row][col] = 1

#             # Recursive call for next row
#             solve_Backtracking(board, row + 1, n)

#             # Backtracking step
#             # Remove queen
#             board[row][col] = 0



# # ---------------- BRANCH AND BOUND ---------------- #

# # Global variable to count solutions
# branch_bound_count = 0


# # Branch and Bound Function
# def solve_BranchBound(board, row, n, columns, diag1, diag2):

#     # Access global counter
#     global branch_bound_count


#     # Base condition
#     if row == n:

#         # Increase solution count
#         branch_bound_count += 1

#         print(f"\nBranch and Bound Solution {branch_bound_count}:\n")

#         # Print board
#         for i in range(n):

#             for j in range(n):

#                 print(board[i][j], end=" ")

#             print()

#         return


#     # Traverse all columns
#     for col in range(n):

#         # Bounding condition

#         # Skip unsafe positions immediately

#         # columns[col]
#         # Checks same column attack

#         # diag1[row-col+n-1]
#         # Checks left diagonal attack

#         # diag2[row+col]
#         # Checks right diagonal attack

#         if columns[col] or diag1[row - col + n - 1] or diag2[row + col]:

#             continue


#         # Place queen
#         board[row][col] = 1

#         # Mark column occupied
#         columns[col] = True

#         # Mark left diagonal occupied
#         diag1[row - col + n - 1] = True

#         # Mark right diagonal occupied
#         diag2[row + col] = True


#         # Recursive call
#         solve_BranchBound(board, row + 1, n, columns, diag1, diag2)


#         # Backtracking step

#         # Remove queen
#         board[row][col] = 0

#         # Unmark column
#         columns[col] = False

#         # Unmark left diagonal
#         diag1[row - col + n - 1] = False

#         # Unmark right diagonal
#         diag2[row + col] = False



# # ---------------- MAIN FUNCTION ---------------- #

# # Main function
# def main():

#     # Input number of queens
#     n = int(input("Enter number of Queens: "))


#     # -------- Backtracking -------- #

#     print("\n========== USING BACKTRACKING ==========")

#     # Create empty board
#     board1 = [[0 for i in range(n)] for j in range(n)]

#     # Start Backtracking
#     solve_Backtracking(board1, 0, n)

#     # Print total solutions
#     print("\nTotal Solutions using Backtracking =", backtracking_count)



#     # -------- Branch and Bound -------- #

#     print("\n========== USING BRANCH AND BOUND ==========")

#     # Create empty board
#     board2 = [[0 for i in range(n)] for j in range(n)]


#     # Array to track occupied columns
#     columns = [False] * n

#     # Array to track left diagonals
#     diag1 = [False] * (2 * n - 1)

#     # Array to track right diagonals
#     diag2 = [False] * (2 * n - 1)


#     # Start Branch and Bound
#     solve_BranchBound(board2, 0, n, columns, diag1, diag2)

#     # Print total solutions
#     print("\nTotal Solutions using Branch and Bound =", branch_bound_count)



# # Driver Code
# if __name__ == "__main__":

#     # Start program
#     main()






#     ##############
#     #questions

#     1. What is N-Queen Problem?
# Place queens safely on chessboard.

# 2. What is Backtracking?
# Try → Fail → Undo → Retry.

# 3. What is Branch and Bound?
# Optimized Backtracking using bounding conditions.

# 4. Why no row checking needed?
# One queen placed per row.

# 5. Why only upper rows checked?
# Queens placed row by row downward.

# 6. Why diagonal checking needed?
# Queens attack diagonally.

# 7. Why arrays used in Branch and Bound?
# Fast attack checking.

# 8. Why size of diagonals array = 2*n-1?
# Maximum diagonals possible.

# 9. Why row-col+n-1 used?
# To avoid negative index.

# 10. Which is faster?
# Branch and Bound.

# 11. Time Complexity?
# Approximately O(N!)

# 12. Why backtracking required?
# To explore all possible solutions.


# Backtracking:
# Checks board repeatedly.

# Branch and Bound:
# Uses arrays for direct checking.

# Branch and Bound is faster because:
# No repeated traversal required.



# Time Complexity
# Backtracking

# O(N!)

# Branch and Bound

# Better than O(N!)
              
# SC- O(N²)

# Board storage + recursion stack.












######################

# Aim
# To solve N-Queen Problem using Backtracking and
# Branch and Bound techniques.
# Theory
# N-Queen Problem places N queens on an N×N chessboard
# such that no queens attack each other.

# Backtracking:
# Tries all possible solutions.
# If conflict occurs, previous step is undone.

# Branch and Bound:
# Optimized version of backtracking.
# Uses bounding conditions to avoid unnecessary checking.

# The problem checks:
# 1. Same column attack
# 2. Left diagonal attack
# 3. Right diagonal attack

# Applications:
# - Artificial Intelligence
# - Constraint Satisfaction
# - Scheduling
# - Optimization Problems
# Algorithm
# Backtracking:
# 1. Place queen row by row
# 2. Check safe position
# 3. If safe:
#       place queen
# 4. Recursively solve next row
# 5. If failed:
#       remove queen and backtrack

# Branch and Bound:
# 1. Use arrays for columns and diagonals
# 2. Skip unsafe positions directly
# 3. Place queens recursively
# 4. Backtrack when needed