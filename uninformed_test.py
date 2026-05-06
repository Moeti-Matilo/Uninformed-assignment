from collections import deque

def bfs(graph, start):
    visited = []
    queue = deque([start])
    
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    return visited

def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited

def iddfs(graph, start, max_depth):
    for depth in range(max_depth + 1):
        visited = []
        dls(graph, start, depth, visited)
        if len(visited) >= len(graph):
            return visited
        if depth == max_depth:
            return visited
    return visited

def dls(graph, node, depth, visited):
    if node not in visited:
        visited.append(node)
    if depth == 0:
        return
    for neighbor in graph[node]:
        if neighbor not in visited:
            dls(graph, neighbor, depth - 1, visited)

# Graph definition - EDIT THIS BASED ON YOUR TREE DIAGRAM
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

print("Graph:")
for node, neighbors in graph.items():
    print(f"  {node}: {neighbors}")

print("\n" + "="*50)
print("SEARCH RESULTS")
print("="*50)

print("BFS:", bfs(graph, 'A'))
print("DFS:", dfs(graph, 'A'))
print("IDDFS:", iddfs(graph, 'A', max_depth=4))