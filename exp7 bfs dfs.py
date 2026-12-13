# Experiment 7: BFS and DFS traversal of a city map

# BFS using adjacency list
def bfs(graph, start):
    visited = []
    queue = [start]
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.append(node)
            for neighbour in graph[node]:
                if neighbour not in visited and neighbour not in queue:
                    queue.append(neighbour)
    return visited


# DFS using adjacency matrix
def dfs(matrix, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for neighbour in range(len(matrix)):
        if matrix[start][neighbour] == 1 and neighbour not in visited:
            dfs(matrix, neighbour, visited)
    return visited

locations = ['A', 'B', 'C', 'D', 'E', 'F']
graph = {
    'A': ['B', 'C'], 'B': ['A', 'D', 'E'],
    'C': ['A', 'F'], 'D': ['B'],
    'E': ['B', 'F'], 'F': ['C', 'E']
}

matrix = [
    [0, 1, 1, 0, 0, 0],
    [1, 0, 0, 1, 1, 0],
    [1, 0, 0, 0, 0, 1],
    [0, 1, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 1],
    [0, 0, 1, 0, 1, 0]
]

print('Locations:', locations)
print('BFS from A:', bfs(graph, 'A'))
print('DFS from A:', [locations[i] for i in dfs(matrix, 0)])
