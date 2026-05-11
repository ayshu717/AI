# A* Algorithm for 8 Puzzle Problem (Dynamic Input)

import heapq


# Goal State
GOAL_STATE = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]


# Node Class
class Node:

    def __init__(self, state, parent, g, h):

        self.state = state    #Stores puzzle configuration.
        self.parent = parent    #Stores previous node.
        self.g = g          # Cost from start
        self.h = h          # Heuristic cost
        self.f = g + h      # Total cost

    def __lt__(self, other):
        return self.f < other.f


# Heuristic Function (Manhattan Distance)
def heuristic(state):

    distance = 0

    for i in range(3):
        for j in range(3):

            value = state[i][j]

            if value != 0:

                goal_x = (value - 1) // 3
                goal_y = (value - 1) % 3

                distance += abs(i - goal_x) + abs(j - goal_y)

    return distance


# Find blank tile position
def find_blank(state):

    for i in range(3):
        for j in range(3):

            if state[i][j] == 0:
                return i, j


# Convert state to tuple for hashing
def state_to_tuple(state):

    return tuple(tuple(row) for row in state)


# Generate neighboring states
def get_neighbors(state):

    neighbors = []

    x, y = find_blank(state)

    moves = [
        (-1, 0),   # Up
        (1, 0),    # Down
        (0, -1),   # Left
        (0, 1)     # Right
    ]

    for dx, dy in moves:

        nx = x + dx
        ny = y + dy

        if 0 <= nx < 3 and 0 <= ny < 3:

            new_state = [row[:] for row in state]

            # Swap blank tile
            new_state[x][y], new_state[nx][ny] = \
                new_state[nx][ny], new_state[x][y]

            neighbors.append(new_state)

    return neighbors


# Print solution path
def print_path(node):

    path = []

    while node:
        path.append(node.state)
        node = node.parent

    path.reverse()

    print("\nSolution Steps:\n")

    step = 0

    for state in path:

        print("Step", step)

        for row in state:
            print(row)

        print()

        step += 1


# A* Algorithm
def a_star(start_state):

    open_list = []

    closed_set = set()

    start_node = Node(
        start_state,
        None,
        0,
        heuristic(start_state)
    )

    heapq.heappush(open_list, start_node)

    while open_list:

        current = heapq.heappop(open_list)

        # Goal Check
        if current.state == GOAL_STATE:

            print("\nGoal State Reached!")
            print("Total Moves =", current.g)

            print_path(current)
            return

        closed_set.add(state_to_tuple(current.state))

        # Generate neighbors
        for neighbor in get_neighbors(current.state):

            if state_to_tuple(neighbor) in closed_set:
                continue

            neighbor_node = Node(
                neighbor,
                current,
                current.g + 1,
                heuristic(neighbor)
            )

            heapq.heappush(open_list, neighbor_node)

    print("No Solution Found")


# Main Function
def main():

    print("Enter the initial state row-wise")
    print("Use 0 for blank space\n")

    start_state = []

    for i in range(3):

        row = list(map(int, input().split()))

        start_state.append(row)

    print("\nInitial State:")

    for row in start_state:
        print(row)

    a_star(start_state)


if __name__ == "__main__":
    main()

















###########################################################################

# # A* Algorithm for 8 Puzzle Problem (Dynamic Input)

# # heapq is used to implement Priority Queue (Min Heap)
# import heapq


# # Goal State of puzzle
# # 0 represents blank tile
# GOAL_STATE = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 0]
# ]


# # Node Class
# # Stores each puzzle state information
# class Node:

#     # Constructor
#     def __init__(self, state, parent, g, h):

#         # Current puzzle configuration
#         self.state = state

#         # Stores previous node for path printing
#         self.parent = parent

#         # Actual cost from start state
#         self.g = g

#         # Heuristic cost (estimated distance to goal)
#         self.h = h

#         # Total cost function
#         # f(n) = g(n) + h(n)
#         self.f = g + h

#     # Used for priority queue comparison
#     # Smaller f value gets higher priority
#     def __lt__(self, other):
#         return self.f < other.f


# # Heuristic Function (Manhattan Distance)

# # Calculates estimated distance from current state to goal state
# def heuristic(state):

#     # Stores total heuristic distance
#     distance = 0

#     # Traverse all rows
#     for i in range(3):

#         # Traverse all columns
#         for j in range(3):

#             # Current tile value
#             value = state[i][j]

#             # Ignore blank tile
#             if value != 0:

#                 # Calculate correct row position in goal state
#                 goal_x = (value - 1) // 3

#                 # Calculate correct column position in goal state
#                 goal_y = (value - 1) % 3

#                 # Manhattan Distance Formula
#                 # |x1-x2| + |y1-y2|

#                 distance += abs(i - goal_x) + abs(j - goal_y)

#     # Return total heuristic distance
#     return distance


# # Find blank tile position
# def find_blank(state):

#     # Traverse all rows
#     for i in range(3):

#         # Traverse all columns
#         for j in range(3):

#             # Find blank tile (0)
#             if state[i][j] == 0:

#                 # Return row and column position
#                 return i, j


# # Convert state to tuple for hashing
# # Lists cannot be stored inside set
# def state_to_tuple(state):

#     # Convert 2D list into tuple
#     return tuple(tuple(row) for row in state)


# # Generate neighboring states
# def get_neighbors(state):

#     # List to store neighbor states
#     neighbors = []

#     # Find blank tile position
#     x, y = find_blank(state)

#     # Possible movements of blank tile
#     moves = [

#         (-1, 0),   # Up
#         (1, 0),    # Down
#         (0, -1),   # Left
#         (0, 1)     # Right
#     ]

#     # Check all possible moves
#     for dx, dy in moves:

#         # New coordinates
#         nx = x + dx
#         ny = y + dy

#         # Boundary condition
#         # Ensure move stays inside board
#         if 0 <= nx < 3 and 0 <= ny < 3:

#             # Create deep copy of state
#             new_state = [row[:] for row in state]

#             # Swap blank tile with adjacent tile
#             new_state[x][y], new_state[nx][ny] = \
#                 new_state[nx][ny], new_state[x][y]

#             # Store new state
#             neighbors.append(new_state)

#     # Return all neighboring states
#     return neighbors


# # Print solution path
# def print_path(node):

#     # Stores complete solution path
#     path = []

#     # Traverse parent nodes backward
#     while node:

#         # Store current state
#         path.append(node.state)

#         # Move to parent node
#         node = node.parent

#     # Reverse path because generated backward
#     path.reverse()

#     print("\nSolution Steps:\n")

#     step = 0

#     # Print all states step by step
#     for state in path:

#         print("Step", step)

#         for row in state:
#             print(row)

#         print()

#         step += 1


# # A* Algorithm
# def a_star(start_state):

#     # Open list stores unexplored nodes
#     open_list = []

#     # Closed set stores visited states
#     closed_set = set()

#     # Create start node
#     start_node = Node(

#         start_state,

#         # Start node has no parent
#         None,

#         # Initial cost from start = 0
#         0,

#         # Calculate heuristic value
#         heuristic(start_state)
#     )

#     # Insert start node into priority queue
#     heapq.heappush(open_list, start_node)

#     # Run until open list becomes empty
#     while open_list:

#         # Remove node with smallest f(n)
#         current = heapq.heappop(open_list)

#         # Goal Check
#         if current.state == GOAL_STATE:

#             print("\nGoal State Reached!")

#             print("Total Moves =", current.g)

#             # Print complete path
#             print_path(current)

#             return

#         # Add current state into visited set
#         closed_set.add(state_to_tuple(current.state))

#         # Generate neighboring states
#         for neighbor in get_neighbors(current.state):

#             # Skip already visited states
#             if state_to_tuple(neighbor) in closed_set:
#                 continue

#             # Create neighbor node
#             neighbor_node = Node(

#                 neighbor,

#                 # Current node becomes parent
#                 current,

#                 # Increase actual cost by 1
#                 current.g + 1,

#                 # Calculate heuristic value
#                 heuristic(neighbor)
#             )

#             # Insert neighbor into priority queue
#             heapq.heappush(open_list, neighbor_node)

#     # If no solution exists
#     print("No Solution Found")


# # Main Function
# def main():

#     print("Enter the initial state row-wise")

#     print("Use 0 for blank space\n")

#     # Stores initial puzzle state
#     start_state = []

#     # Input puzzle rows
#     for i in range(3):

#         row = list(map(int, input().split()))

#         start_state.append(row)

#     print("\nInitial State:")

#     # Print initial puzzle
#     for row in start_state:
#         print(row)

#     # Start A* Algorithm
#     a_star(start_state)


# # Driver Code
# if __name__ == "__main__":

#     # Run main function
#     main()






############

# what is A* Algorithm?
# A* is an informed search algorithm used to find shortest path.

# It uses:
# f(n) = g(n) + h(n)

# Where:

# g(n) = actual cost from start
# h(n) = heuristic estimated cost
# f(n) = total cost

# A* always selects node with minimum f(n).


# A* Formula

# f(n)=g(n)+h(n)


# ###############

# #Questions

# 1. What is A* Algorithm?
# A heuristic search algorithm used for shortest path finding.

# 2. Formula of A*?
# f(n) = g(n) + h(n)

# 3. What is g(n)?
# Actual cost from start node.

# 4. What is h(n)?
# Estimated cost to reach goal state.

# 5. What heuristic is used?
# Manhattan Distance.

# 6. Why Manhattan Distance used?
# Because tiles move only horizontally and vertically.

# 7. What is Open List?
# Stores unexplored nodes.

# 8. What is Closed Set?
# Stores visited states.

# 9. Why heapq used?
# To get node with minimum f(n).

# 10. Why tuple conversion needed?
# Lists are unhashable and cannot be stored in set.

# 11. Why parent node stored?
# To print solution path.

# 12. Is A* optimal?
# Yes, if heuristic is admissible.

# 13. What is admissible heuristic?
# A heuristic that never overestimates actual cost.


# 1 2 3
# 4 0 6
# 7 5 8







#############

# Aim
# To implement A* Search Algorithm for solving the 8-Puzzle Problem.
# Theory
# A* Algorithm is an informed search algorithm used for shortest path
# and state space search problems.

# The 8-Puzzle Problem consists of:
# 1. Eight numbered tiles
# 2. One blank space

# The objective is to reach the goal state by sliding tiles.

# A* Algorithm uses:
# f(n) = g(n) + h(n)

# Where:
# g(n) = actual cost from start state
# h(n) = heuristic estimated cost
# f(n) = total cost

# This practical uses Manhattan Distance heuristic.

# Applications:
# - Puzzle solving
# - Robotics
# - Path finding
# - AI search systems
# Algorithm
# 1. Create initial state
# 2. Insert initial node into priority queue
# 3. Remove node with minimum f(n)
# 4. Check goal state
# 5. Generate neighboring states
# 6. Calculate heuristic value
# 7. Insert neighbors into queue
# 8. Repeat until goal found