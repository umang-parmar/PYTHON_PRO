Practical-9
Aim: Implementation of Graph traversal

1. Depth first search:-
⇒DFS explores a graph as deep as possible before backtracking.
Uses stack (or recursion)
Goes deep → then backtracks
Code:
def dfs_iterative(graph, start):
    visited = set()
    stack = [start]

    while stack:
        node = stack.pop()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor in reversed(graph[node]):
                stack.append(neighbor)


# Example graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

# Call DFS
dfs_iterative(graph, 'A')


Output:


2 Breath first search:-
⇒BFS explores the graph level by level.
Uses queue
Visits all neighbors first, then moves deeper 
Code:

from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])

    visited.add(start)

    while queue:
        node = queue.popleft()
        print(node, end=" ")

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# Example graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Call BFS
bfs(graph, 'A')



Output:







