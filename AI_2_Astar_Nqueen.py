# A* Algorithm for N-Queen Problem

class Node:
    def __init__(self, board, row, g_cost):

        self.board = board          # Current board
        self.row = row              # Current row
        self.g = g_cost             # Cost so far
        self.h = self.heuristic()   # Heuristic value
        self.f = self.g + self.h    # Total cost

    # Heuristic Function
    # Counts number of attacking queens
    def heuristic(self):

        attacks = 0
        n = len(self.board)

        positions = []

        for i in range(n):
            for j in range(n):
                if self.board[i][j] == 1:
                    positions.append((i, j))

        for i in range(len(positions)):
            for j in range(i + 1, len(positions)):

                r1, c1 = positions[i]
                r2, c2 = positions[j]

                # Same column
                if c1 == c2:
                    attacks += 1

                # Same diagonal
                if abs(r1 - r2) == abs(c1 - c2):
                    attacks += 1

        return attacks


# Check whether queen can be placed safely
def isSafe(board, row, col, n):

    for i in range(row):
        if board[i][col] == 1:
            return False

    i = row
    j = col

    # Upper left diagonal
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    i = row
    j = col

    # Upper right diagonal
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


# A* Search Algorithm
def AStar_NQueen(n):

    open_list = []

    # Initial empty board
    board = [[0 for i in range(n)] for j in range(n)]

    start = Node(board, 0, 0)

    open_list.append(start)

    while open_list:

        # Sort according to f = g + h
        open_list.sort(key=lambda x: x.f)

        current = open_list.pop(0)

        # Goal state
        if current.row == n and current.h == 0:
            return current.board

        # Generate child nodes
        if current.row < n:

            for col in range(n):

                if isSafe(current.board, current.row, col, n):

                    new_board = [r[:] for r in current.board]

                    new_board[current.row][col] = 1

                    child = Node(new_board,
                                 current.row + 1,
                                 current.g + 1)

                    open_list.append(child)

    return None


# Print board
def printBoard(board, n):

    print("\nSolution Board:\n")

    for i in range(n):
        for j in range(n):
            print(board[i][j], end=" ")
        print()


# Main Function
def main():

    n = int(input("Enter number of Queens: "))

    solution = AStar_NQueen(n)

    if solution:
        printBoard(solution, n)
    else:
        print("No solution exists")


if __name__ == "__main__":
    main()















    ##################################################################

#     # A* Algorithm for N-Queen Problem

# # Node class stores board information
# class Node:

#     # Constructor
#     def __init__(self, board, row, g_cost):

#         # Current chess board
#         self.board = board

#         # Current row where next queen will be placed
#         self.row = row

#         # Actual cost from start node
#         self.g = g_cost

#         # Heuristic value
#         # Number of attacking queens
#         self.h = self.heuristic()

#         # Total cost function
#         # f(n) = g(n) + h(n)
#         self.f = self.g + self.h


#     # Heuristic Function
#     # Counts attacking queen pairs
#     def heuristic(self):

#         # Total attacking pairs
#         attacks = 0

#         # Board size
#         n = len(self.board)

#         # Stores queen positions
#         positions = []

#         # Traverse board
#         for i in range(n):
#             for j in range(n):

#                 # If queen found
#                 if self.board[i][j] == 1:

#                     # Store queen position
#                     positions.append((i, j))

#         # Compare every queen pair
#         for i in range(len(positions)):
#             for j in range(i + 1, len(positions)):

#                 # Coordinates of first queen
#                 r1, c1 = positions[i]

#                 # Coordinates of second queen
#                 r2, c2 = positions[j]

#                 # Same column attack
#                 if c1 == c2:
#                     attacks += 1

#                 # Same diagonal attack
#                 if abs(r1 - r2) == abs(c1 - c2):
#                     attacks += 1

#         # Return heuristic value
#         return attacks


# # Function to check safe queen placement
# def isSafe(board, row, col, n):

#     # Check same column
#     for i in range(row):

#         # If queen already present
#         if board[i][col] == 1:
#             return False

#     i = row
#     j = col

#     # Check upper left diagonal
#     while i >= 0 and j >= 0:

#         # Queen found
#         if board[i][j] == 1:
#             return False

#         # Move diagonally upward left
#         i -= 1
#         j -= 1

#     i = row
#     j = col

#     # Check upper right diagonal
#     while i >= 0 and j < n:

#         # Queen found
#         if board[i][j] == 1:
#             return False

#         # Move diagonally upward right
#         i -= 1
#         j += 1

#     # Position is safe
#     return True


# # A* Search Algorithm
# def AStar_NQueen(n):

#     # Open list stores unexplored nodes
#     open_list = []

#     # Create empty chess board
#     board = [[0 for i in range(n)] for j in range(n)]

#     # Create start node
#     start = Node(board, 0, 0)

#     # Insert start node into open list
#     open_list.append(start)

#     # Run until open list becomes empty
#     while open_list:

#         # Sort nodes according to lowest f(n)
#         open_list.sort(key=lambda x: x.f)

#         # Remove node with minimum f value
#         current = open_list.pop(0)

#         # Goal state condition
#         # All queens placed and no attacks
#         if current.row == n and current.h == 0:

#             # Return solved board
#             return current.board

#         # Generate child nodes
#         if current.row < n:

#             # Try placing queen in every column
#             for col in range(n):

#                 # Check safe placement
#                 if isSafe(current.board, current.row, col, n):

#                     # Create deep copy of board
#                     new_board = [r[:] for r in current.board]

#                     # Place queen
#                     new_board[current.row][col] = 1

#                     # Create child node
#                     child = Node(

#                         new_board,

#                         # Move to next row
#                         current.row + 1,

#                         # Increase actual cost
#                         current.g + 1
#                     )

#                     # Add child node into open list
#                     open_list.append(child)

#     # No solution found
#     return None


# # Function to print board
# def printBoard(board, n):

#     print("\nSolution Board:\n")

#     # Traverse board rows
#     for i in range(n):

#         # Traverse board columns
#         for j in range(n):

#             # Print board element
#             print(board[i][j], end=" ")

#         print()


# # Main Function
# def main():

#     # Input number of queens
#     n = int(input("Enter number of Queens: "))

#     # Run A* N-Queen Algorithm
#     solution = AStar_NQueen(n)

#     # If solution exists
#     if solution:

#         # Print solution board
#         printBoard(solution, n)

#     else:
#         print("No solution exists")


# # Driver Code
# if __name__ == "__main__":

#     # Start program
#     main()



#############

# A* is an informed search algorithm.

# It finds optimal solution using:

# f(n) = g(n) + h(n)

# Where:

# g(n) = Actual cost from start
# h(n) = Heuristic estimated cost
# f(n) = Total cost

# A* always selects node with minimum f(n).



############
#Questions

# 1. What is A* Algorithm?
# An informed search algorithm using heuristic.

# 2. Formula of A*?
# f(n)=g(n)+h(n)

# 3. What is g(n)?
# Actual cost from start node.

# 4. What is h(n)?
# Estimated cost to goal.

# 5. What heuristic used here?
# Number of attacking queens.

# 6. Why lower heuristic is better?
# Fewer attacking queens means closer to solution.

# 7. What is Open List?
# Stores unexplored nodes.

# 8. Why sorting open_list needed?
# To select node with minimum f(n).

# 9. What is goal condition?
# All queens placed and h(n)=0.

# 10. Why deep copy used?
# To avoid modifying original board.

# 11. Why recursion not used here?
# A* uses state-space search instead.

# 12. What is admissible heuristic?
# A heuristic that never overestimates.


# #############

# Time Complexity:
# O(N!)

# Space Complexity:
# High / Exponential











###############


# Aim
# To solve N-Queen Problem using A* Search Algorithm.
# Theory
# N-Queen Problem is a classical AI problem in which N queens
# must be placed on an N×N chessboard such that:

# 1. No two queens attack each other
# 2. No same row
# 3. No same column
# 4. No same diagonal

# A* Algorithm is used to search optimal board states.

# The heuristic function counts attacking queens.

# Lower heuristic value indicates better board configuration.

# Applications:
# - Artificial Intelligence
# - Constraint Satisfaction Problems
# - Scheduling Problems
# - Resource Allocation
# Algorithm
# 1. Create empty chessboard
# 2. Place queens row by row
# 3. Calculate heuristic value
# 4. Select node with minimum f(n)
# 5. Generate child states
# 6. Repeat until all queens safely placed