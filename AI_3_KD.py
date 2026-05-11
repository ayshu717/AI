import heapq

# ---------------- Dijkstra's Algorithm ----------------
def dijkstra(graph, start, n):
    dist = [float('inf')] * n
    dist[start] = 0

    pq = []
    heapq.heappush(pq, (0, start))

    while pq:
        current_dist, u = heapq.heappop(pq)

        for v, weight in graph[u]:
            if dist[v] > current_dist + weight:
                dist[v] = current_dist + weight
                heapq.heappush(pq, (dist[v], v))

    print("\nShortest distances from source:")
    for i in range(n):
        print(f"Vertex {i} -> Distance {dist[i]}")


# ---------------- Kruskal's Algorithm ----------------
class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = []

    def add_edge(self, u, v, w):
        self.graph.append([u, v, w])

    def find(self, parent, i):
        if parent[i] != i:
            parent[i] = self.find(parent, parent[i])
        return parent[i]

    def union(self, parent, rank, x, y):
        root_x = self.find(parent, x)
        root_y = self.find(parent, y)

        if rank[root_x] < rank[root_y]:
            parent[root_x] = root_y
        elif rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
        else:
            parent[root_y] = root_x
            rank[root_x] += 1

    def kruskal_mst(self):
        result = []
        i, e = 0, 0

        self.graph.sort(key=lambda item: item[2])

        parent = []
        rank = []

        for node in range(self.V):
            parent.append(node)
            rank.append(0)

        while e < self.V - 1 and i < len(self.graph):
            u, v, w = self.graph[i]
            i += 1

            x = self.find(parent, u)
            y = self.find(parent, v)

            if x != y:
                result.append([u, v, w])
                e += 1
                self.union(parent, rank, x, y)

        print("\nEdges in MST:")
        total_cost = 0
        for u, v, w in result:
            print(f"{u} -- {v} == {w}")
            total_cost += w
        print("Total Cost:", total_cost)


# ---------------- Menu Driven Program ----------------
def main():
    while True:
        print("\n===== MENU =====")
        print("1. Kruskal Algorithm")
        print("2. Dijkstra Algorithm")
        print("3. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            # -------- Kruskal Input --------
            V = int(input("Enter number of vertices: "))
            E = int(input("Enter number of edges: "))

            g = Graph(V)

            print("Enter edges (u v weight):")
            for _ in range(E):
                u, v, w = map(int, input().split())
                g.add_edge(u, v, w)

            g.kruskal_mst()

        elif choice == 2:
            # -------- Dijkstra Input --------
            n = int(input("Enter number of vertices: "))
            e = int(input("Enter number of edges: "))

            graph = {i: [] for i in range(n)}

            print("Enter edges (u v weight):")
            for _ in range(e):
                u, v, w = map(int, input().split())
                graph[u].append((v, w))
                graph[v].append((u, w))  # remove this line if graph is directed

            start = int(input("Enter source vertex: "))
            dijkstra(graph, start, n)

        elif choice == 3:
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Try again.")


# Run program
main()




















###############################################################

# # heapq library is used for Priority Queue implementation
# import heapq


# # ---------------- Dijkstra's Algorithm ----------------

# # Function to find shortest path from source vertex
# def dijkstra(graph, start, n):

#     # Distance array initialized with infinity
#     dist = [float('inf')] * n

#     # Distance from source to itself is 0
#     dist[start] = 0

#     # Priority Queue (Min Heap)
#     pq = []

#     # Insert source node into priority queue
#     # Format: (distance, vertex)
#     heapq.heappush(pq, (0, start))

#     # Run until queue becomes empty
#     while pq:

#         # Remove node with minimum distance
#         current_dist, u = heapq.heappop(pq)

#         # Traverse all neighbors
#         for v, weight in graph[u]:

#             # Relaxation Condition
#             # Check if shorter path found
#             if dist[v] > current_dist + weight:

#                 # Update shortest distance
#                 dist[v] = current_dist + weight

#                 # Insert updated node into priority queue
#                 heapq.heappush(pq, (dist[v], v))

#     # Print shortest distances
#     print("\nShortest distances from source:")

#     for i in range(n):

#         print(f"Vertex {i} -> Distance {dist[i]}")


# # ---------------- Kruskal's Algorithm ----------------

# # Graph Class
# class Graph:

#     # Constructor
#     def __init__(self, vertices):

#         # Total vertices
#         self.V = vertices

#         # Stores all edges
#         self.graph = []


#     # Function to add edge
#     def add_edge(self, u, v, w):

#         # Store edge as [source, destination, weight]
#         self.graph.append([u, v, w])


#     # Find function for Disjoint Set
#     # Finds parent of node
#     def find(self, parent, i):

#         # Path Compression
#         if parent[i] != i:

#             parent[i] = self.find(parent, parent[i])

#         return parent[i]


#     # Union Function
#     # Combines two sets
#     def union(self, parent, rank, x, y):

#         # Find roots
#         root_x = self.find(parent, x)
#         root_y = self.find(parent, y)

#         # Union by Rank

#         # Attach smaller rank tree below larger rank tree
#         if rank[root_x] < rank[root_y]:

#             parent[root_x] = root_y

#         elif rank[root_x] > rank[root_y]:

#             parent[root_y] = root_x

#         else:

#             # If ranks equal
#             parent[root_y] = root_x

#             # Increase rank
#             rank[root_x] += 1


#     # Kruskal MST Algorithm
#     def kruskal_mst(self):

#         # Stores MST edges
#         result = []

#         # Edge counter
#         i = 0

#         # Result edge counter
#         e = 0

#         # Sort edges according to weight
#         self.graph.sort(key=lambda item: item[2])

#         # Parent array
#         parent = []

#         # Rank array
#         rank = []

#         # Initialize parent and rank
#         for node in range(self.V):

#             # Initially each node is its own parent
#             parent.append(node)

#             # Initial rank = 0
#             rank.append(0)

#         # MST contains V-1 edges
#         while e < self.V - 1 and i < len(self.graph):

#             # Get next minimum edge
#             u, v, w = self.graph[i]

#             i += 1

#             # Find roots
#             x = self.find(parent, u)
#             y = self.find(parent, v)

#             # If cycle not formed
#             if x != y:

#                 # Add edge into MST
#                 result.append([u, v, w])

#                 e += 1

#                 # Merge sets
#                 self.union(parent, rank, x, y)

#         # Print MST edges
#         print("\nEdges in MST:")

#         total_cost = 0

#         for u, v, w in result:

#             print(f"{u} -- {v} == {w}")

#             total_cost += w

#         print("Total Cost:", total_cost)


# # ---------------- Menu Driven Program ----------------

# # Main Function
# def main():

#     # Infinite loop
#     while True:

#         print("\n===== MENU =====")
#         print("1. Kruskal Algorithm")
#         print("2. Dijkstra Algorithm")
#         print("3. Exit")

#         # User choice
#         choice = int(input("Enter your choice: "))

#         # ---------------- Kruskal ----------------
#         if choice == 1:

#             # Input number of vertices
#             V = int(input("Enter number of vertices: "))

#             # Input number of edges
#             E = int(input("Enter number of edges: "))

#             # Create graph object
#             g = Graph(V)

#             print("Enter edges (u v weight):")

#             # Input all edges
#             for _ in range(E):

#                 u, v, w = map(int, input().split())

#                 # Add edge into graph
#                 g.add_edge(u, v, w)

#             # Run Kruskal Algorithm
#             g.kruskal_mst()


#         # ---------------- Dijkstra ----------------
#         elif choice == 2:

#             # Number of vertices
#             n = int(input("Enter number of vertices: "))

#             # Number of edges
#             e = int(input("Enter number of edges: "))

#             # Adjacency List
#             graph = {i: [] for i in range(n)}

#             print("Enter edges (u v weight):")

#             # Input graph edges
#             for _ in range(e):

#                 u, v, w = map(int, input().split())

#                 # Undirected graph connection
#                 graph[u].append((v, w))
#                 graph[v].append((u, w))

#                 # Remove above line for directed graph

#             # Input source vertex
#             start = int(input("Enter source vertex: "))

#             # Run Dijkstra Algorithm
#             dijkstra(graph, start, n)


#         # ---------------- Exit ----------------
#         elif choice == 3:

#             print("Exiting program...")

#             break


#         # Invalid menu choice
#         else:

#             print("Invalid choice! Try again.")


# # Driver Code

# # Start program execution
# main()



# #########

# Dijkstra Algorithm finds shortest path from source vertex
# to all other vertices in weighted graph.

# It works only for:
# Non-negative edge weights.


# Dijkstra Logic
# 1. Start from source node
# 2. Select minimum distance node
# 3. Update neighboring distances
# 4. Repeat until all nodes visited




# Kruskal Algorithm finds Minimum Spanning Tree (MST).

# MST connects all vertices with:
# 1. Minimum total cost
# 2. No cycles



# ######

# 1. What is Dijkstra Algorithm?
# Shortest path algorithm.

# 2. What is Kruskal Algorithm?
# Minimum Spanning Tree algorithm.

# 3. What is MST?
# Tree connecting all vertices with minimum cost.

# 4. Which data structure used in Dijkstra?
# Priority Queue (Min Heap).

# 5. Which data structure used in Kruskal?
# Disjoint Set Union (DSU).

# 6. Why sorting edges needed in Kruskal?
# To select minimum weight edge first.

# 7. What is relaxation in Dijkstra?
# Updating shorter distance.

# 8. Why Dijkstra fails for negative weights?
# Can produce incorrect shortest paths.

# 9. What is cycle?
# Closed loop in graph.

# 10. Why cycle avoided in MST?
# Tree cannot contain cycle.

# 11. What is Union Find?
# Technique to detect cycles.

# 12. What is Path Compression?
# Optimization in find().

# 13. What is Union by Rank?
# Attach smaller tree below larger tree.

# Dijkstra:
# O(V + E)

# Kruskal:
# O(V + E)





# #######

# #IPS
# #dijktra
# 2

# 5
# 6

# 0 1 2
# 0 2 4
# 1 2 1
# 1 3 7
# 2 4 3
# 3 4 1

# 0

# #kruskal

# 1

# 4
# 5

# 0 1 10
# 0 2 6
# 0 3 5
# 1 3 15
# 2 3 4














########################

# Dijkstra's Algorithm
# Aim
# To implement Dijkstra's Algorithm for finding shortest path
# in weighted graph.
# Theory
# Dijkstra's Algorithm is a greedy algorithm used to find
# shortest path from source vertex to all other vertices
# in a weighted graph.

# The algorithm always selects the vertex with minimum distance.

# It works only for graphs with non-negative edge weights.

# Priority Queue is used for efficient minimum distance selection.

# Applications:
# - GPS Navigation
# - Network Routing
# - Map Systems
# - Communication Networks
# Algorithm
# 1. Initialize all distances as infinity
# 2. Set source distance as 0
# 3. Insert source into priority queue
# 4. Select minimum distance node
# 5. Update neighboring distances
# 6. Repeat until queue becomes empty
# Kruskal's Algorithm
# Aim
# To implement Kruskal's Algorithm for finding Minimum
# Spanning Tree (MST).
# Theory
# Kruskal's Algorithm is a greedy algorithm used to find
# Minimum Spanning Tree (MST) of a weighted graph.

# Minimum Spanning Tree:
# 1. Connects all vertices
# 2. Has minimum total edge cost
# 3. Contains no cycles

# The algorithm sorts edges according to weight and
# selects smallest edges without forming cycle.

# Disjoint Set Union (DSU) is used for cycle detection.

# Applications:
# - Network Design
# - Cable Routing
# - Road Construction
# - Electrical Networks
# Algorithm
# 1. Sort all edges by weight
# 2. Select smallest edge
# 3. Check cycle using DSU
# 4. If no cycle:
#       add edge into MST
# 5. Repeat until V-1 edges selected