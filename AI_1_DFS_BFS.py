# Practical: DFS and BFS with Path Finding (Undirected Graph)

from collections import deque

# ----------- Create Graph -----------
def create_graph():
    graph = {}
    n = int(input("Enter number of nodes: "))
    
    for i in range(n):
        node = input(f"Enter node {i+1}: ")
        graph[node] = []
    
    e = int(input("Enter number of edges: "))
    
    for i in range(e):
        u = input("Enter first node of edge: ")
        v = input("Enter second node of edge: ")
        
        # Undirected Graph
        graph[u].append(v)
        graph[v].append(u)
    
    return graph


# ----------- DFS Traversal -----------
def dfs_traversal(graph, node, visited, traversal):
    visited.add(node)
    traversal.append(node)
    
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_traversal(graph, neighbor, visited, traversal)


# ----------- DFS Path (Recursive) -----------
def dfs_path(graph, node, target, visited, parent):
    visited.add(node)
    
    if node == target:
        return True
    
    for neighbor in graph[node]:
        if neighbor not in visited:
            parent[neighbor] = node
            if dfs_path(graph, neighbor, target, visited, parent):
                return True
    
    return False


# ----------- BFS Traversal -----------
def bfs_traversal(graph, start):
    visited = set()
    queue = deque()
    traversal = []
    
    queue.append(start)
    visited.add(start)
    
    while queue:
        node = queue.popleft()
        traversal.append(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return traversal


# ----------- BFS Path -----------
def bfs_path(graph, start, target):
    visited = set()
    queue = deque()
    parent = {}
    
    queue.append(start)
    visited.add(start)
    parent[start] = None
    
    while queue:
        node = queue.popleft()
        
        if node == target:
            # Backtrack path
            path = []
            curr = target
            while curr is not None:
                path.append(curr)
                curr = parent[curr]
            
            path.reverse()
            return path
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                queue.append(neighbor)
    
    return None


# ----------- Main Menu -----------
def main():
    graph = create_graph()
    
    while True:
        print("\n----- MENU -----")
        print("1. DFS Traversal & Path")
        print("2. BFS Traversal & Path")
        print("3. Exit")
        
        choice = int(input("Enter your choice: "))
        
        # ----------- DFS -----------
        if choice == 1:
            start = input("Enter start node: ")
            target = input("Enter target node: ")
            
            # Traversal
            visited = set()
            traversal = []
            dfs_traversal(graph, start, visited, traversal)
            
            print("DFS Traversal:", traversal)
            
            # Path
            visited = set()
            parent = {}
            parent[start] = None
            
            found = dfs_path(graph, start, target, visited, parent)
            
            if found:
                path = []
                curr = target
                while curr is not None:
                    path.append(curr)
                    curr = parent[curr]
                
                path.reverse()
                
                print("Target found!")
                print("Path:", path)
            else:
                print("Target not found!")
        
        
        # ----------- BFS -----------
        elif choice == 2:
            start = input("Enter start node: ")
            target = input("Enter target node: ")
            
            # Traversal
            traversal = bfs_traversal(graph, start)
            print("BFS Traversal:", traversal)
            
            # Path
            path = bfs_path(graph, start, target)
            
            if path:
                print("Target found!")
                print("Path:", path)
            else:
                print("Target not found!")
        
        
        # ----------- Exit -----------
        elif choice == 3:
            print("Exiting program...")
            break
        
        else:
            print("Invalid choice!")


# ----------- Run Program -----------
main()

















#######################################################

# # Practical: DFS and BFS with Path Finding (Undirected Graph)

# # deque is imported for implementing Queue in BFS
# from collections import deque


# # ----------- Create Graph -----------

# # Function to create graph using adjacency list
# def create_graph():

#     # Empty dictionary to store graph
#     graph = {}

#     # Input total number of nodes
#     n = int(input("Enter number of nodes: "))

#     # Loop to input all node names
#     for i in range(n):

#         # Input node name
#         node = input(f"Enter node {i+1}: ")

#         # Create empty adjacency list for node
#         graph[node] = []

#     # Input total edges
#     e = int(input("Enter number of edges: "))

#     # Loop to input all edges
#     for i in range(e):

#         # Input first node
#         u = input("Enter first node of edge: ")

#         # Input second node
#         v = input("Enter second node of edge: ")

#         # Undirected Graph
#         # Add connection both sides

#         graph[u].append(v)
#         graph[v].append(u)

#     # Return completed graph
#     return graph


# # ----------- DFS Traversal -----------

# # Function for DFS Traversal using recursion
# def dfs_traversal(graph, node, visited, traversal):

#     # Mark node visited
#     visited.add(node)

#     # Store node in traversal list
#     traversal.append(node)

#     # Visit all neighboring nodes
#     for neighbor in graph[node]:

#         # Visit only unvisited nodes
#         if neighbor not in visited:

#             # Recursive DFS call
#             dfs_traversal(graph, neighbor, visited, traversal)


# # ----------- DFS Path (Recursive) -----------

# # Function to find path using DFS
# def dfs_path(graph, node, target, visited, parent):

#     # Mark current node visited
#     visited.add(node)

#     # If target found
#     if node == target:
#         return True

#     # Traverse neighbors
#     for neighbor in graph[node]:

#         # Check unvisited neighbor
#         if neighbor not in visited:

#             # Store parent of neighbor
#             parent[neighbor] = node

#             # Recursive DFS search
#             if dfs_path(graph, neighbor, target, visited, parent):

#                 # Return True if target found
#                 return True

#     # Return False if target not found
#     return False


# # ----------- BFS Traversal -----------

# # Function for BFS Traversal
# def bfs_traversal(graph, start):

#     # Set to store visited nodes
#     visited = set()

#     # Queue for BFS
#     queue = deque()

#     # List to store traversal
#     traversal = []

#     # Insert starting node into queue
#     queue.append(start)

#     # Mark start node visited
#     visited.add(start)

#     # Run until queue becomes empty
#     while queue:

#         # Remove front element from queue
#         node = queue.popleft()

#         # Add node to traversal
#         traversal.append(node)

#         # Traverse neighbors
#         for neighbor in graph[node]:

#             # Visit only unvisited nodes
#             if neighbor not in visited:

#                 # Mark neighbor visited
#                 visited.add(neighbor)

#                 # Insert neighbor into queue
#                 queue.append(neighbor)

#     # Return BFS traversal
#     return traversal


# # ----------- BFS Path -----------

# # Function to find shortest path using BFS
# def bfs_path(graph, start, target):

#     # Set to store visited nodes
#     visited = set()

#     # Queue for BFS
#     queue = deque()

#     # Dictionary to store parent nodes
#     parent = {}

#     # Insert start node into queue
#     queue.append(start)

#     # Mark start visited
#     visited.add(start)

#     # Start node has no parent
#     parent[start] = None

#     # BFS loop
#     while queue:

#         # Remove front node
#         node = queue.popleft()

#         # If target found
#         if node == target:

#             # Backtrack path
#             path = []

#             # Start from target
#             curr = target

#             # Traverse backward using parent dictionary
#             while curr is not None:

#                 # Store node in path
#                 path.append(curr)

#                 # Move to parent node
#                 curr = parent[curr]

#             # Reverse path because path generated backward
#             path.reverse()

#             # Return shortest path
#             return path

#         # Traverse neighbors
#         for neighbor in graph[node]:

#             # Visit only unvisited neighbors
#             if neighbor not in visited:

#                 # Mark visited
#                 visited.add(neighbor)

#                 # Store parent node
#                 parent[neighbor] = node

#                 # Insert into queue
#                 queue.append(neighbor)

#     # Return None if target not found
#     return None


# # ----------- Main Menu -----------

# # Main function
# def main():

#     # Create graph
#     graph = create_graph()

#     # Infinite menu loop
#     while True:

#         print("\n----- MENU -----")
#         print("1. DFS Traversal & Path")
#         print("2. BFS Traversal & Path")
#         print("3. Exit")

#         # Input user choice
#         choice = int(input("Enter your choice: "))

#         # ----------- DFS -----------

#         if choice == 1:

#             # Input source node
#             start = input("Enter start node: ")

#             # Input target node
#             target = input("Enter target node: ")

#             # Empty visited set
#             visited = set()

#             # Empty traversal list
#             traversal = []

#             # Perform DFS Traversal
#             dfs_traversal(graph, start, visited, traversal)

#             # Print DFS traversal
#             print("DFS Traversal:", traversal)

#             # Path Finding Section

#             # Reset visited set
#             visited = set()

#             # Parent dictionary
#             parent = {}

#             # Start node has no parent
#             parent[start] = None

#             # DFS path search
#             found = dfs_path(graph, start, target, visited, parent)

#             # If path found
#             if found:

#                 path = []

#                 curr = target

#                 # Backtrack path
#                 while curr is not None:

#                     path.append(curr)

#                     curr = parent[curr]

#                 # Reverse path
#                 path.reverse()

#                 print("Target found!")
#                 print("Path:", path)

#             else:
#                 print("Target not found!")


#         # ----------- BFS -----------

#         elif choice == 2:

#             # Input source node
#             start = input("Enter start node: ")

#             # Input target node
#             target = input("Enter target node: ")

#             # Perform BFS Traversal
#             traversal = bfs_traversal(graph, start)

#             print("BFS Traversal:", traversal)

#             # Find shortest path using BFS
#             path = bfs_path(graph, start, target)

#             # If path found
#             if path:

#                 print("Target found!")
#                 print("Path:", path)

#             else:
#                 print("Target not found!")


#         # ----------- Exit -----------

#         elif choice == 3:

#             print("Exiting program...")

#             # Exit loop
#             break

#         # Invalid menu option
#         else:
#             print("Invalid choice!")


# # ----------- Run Program -----------

# # Start program execution
# main()



##############

#Questions

# 1. What is Graph?
# Graph is a collection of vertices and edges.

# 2. What is DFS?
# DFS explores graph deeply before backtracking.

# 3. What is BFS?
# BFS explores graph level by level.

# 4. Which data structure is used in DFS?
# Stack / Recursion.

# 5. Which data structure is used in BFS?
# Queue.

# 6. Why visited set is used?
# To avoid revisiting nodes and infinite loops.

# 7. Why parent dictionary is used?
# To reconstruct path.

# 8. Which gives shortest path?
# BFS in unweighted graph.

# 9. Difference between DFS and BFS?

# DFS:
# - Deep traversal
# - Uses recursion/stack

# BFS:
# - Level order traversal
# - Uses queue

# 10. Time Complexity and space of DFS and BFS?
# O(V + E)  O(V)

# 11. Why reverse() used in path?
# Because path generated from target to source.


#############

#INPUTS
#DFS
# Enter number of nodes: 4

# Enter node 1: A
# Enter node 2: B
# Enter node 3: C
# Enter node 4: D

# Enter number of edges: 4

# Enter first node of edge: A
# Enter second node of edge: B

# Enter first node of edge: A
# Enter second node of edge: C

# Enter first node of edge: B
# Enter second node of edge: D

# Enter first node of edge: C
# Enter second node of edge: D

# ----- MENU -----
# 1. DFS Traversal & Path
# 2. BFS Traversal & Path
# 3. Exit

# Enter your choice: 1

# Enter start node: A
# Enter target node: D

#BFS

# Enter number of nodes: 5

# Enter node 1: A
# Enter node 2: B
# Enter node 3: C
# Enter node 4: D
# Enter node 5: E

# Enter number of edges: 5

# Enter first node of edge: A
# Enter second node of edge: B

# Enter first node of edge: A
# Enter second node of edge: C

# Enter first node of edge: B
# Enter second node of edge: D

# Enter first node of edge: C
# Enter second node of edge: E

# Enter first node of edge: D
# Enter second node of edge: E

# ----- MENU -----
# 1. DFS Traversal & Path
# 2. BFS Traversal & Path
# 3. Exit

# Enter your choice: 2

# Enter start node: A
# Enter target node: E




#########
# ppr

# Aim
# To implement Depth First Search (DFS) and Breadth First Search (BFS)
# traversal and path finding in a graph using Python.
# Theory
# Graph Traversal is the process of visiting all vertices in a graph.

# DFS (Depth First Search):
# DFS explores nodes deeply before backtracking.
# It uses recursion or stack data structure.

# BFS (Breadth First Search):
# BFS explores nodes level by level.
# It uses queue data structure.

# In this practical:
# 1. Graph is represented using adjacency list.
# 2. DFS traversal and path finding are implemented.
# 3. BFS traversal and shortest path finding are implemented.

# Applications:
# - Path finding
# - Network routing
# - Web crawling
# - Social networks
# - AI search problems
# Algorithm
# DFS Algorithm:
# 1. Start from source node
# 2. Mark node visited
# 3. Visit unvisited neighbors recursively
# 4. Repeat until all nodes visited

# BFS Algorithm:
# 1. Insert source node into queue
# 2. Mark node visited
# 3. Remove node from queue
# 4. Visit all unvisited neighbors
# 5. Insert neighbors into queue
# 6. Repeat until queue becomes empty













