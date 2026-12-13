# Assignment 8: Pizza delivery using Minimum Spanning Tree
# Kruskal's algorithm

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.edges = []

    def add_edge(self, u, v, time):
        self.edges.append((time, u, v))

def find(parent, i):
    if parent[i] != i:
        parent[i] = find(parent, parent[i])
    return parent[i]

def kruskal(graph):
    graph.edges.sort()                      # smallest delivery time first
    parent = list(range(graph.V))
    mst = []
    total_time = 0
    for time, u, v in graph.edges:
        root_u = find(parent, u)
        root_v = find(parent, v)
        if root_u != root_v:                # no cycle: take this road
            parent[root_u] = root_v
            mst.append((u, v, time))
            total_time += time
    return mst, total_time

# -------- Main Program --------
locations = ["Pizza Shop", "Area A", "Area B", "Area C", "Area D"]
g = Graph(len(locations))
g.add_edge(0, 1, 10)    # Pizza Shop - Area A : 10 min
g.add_edge(0, 2, 6)     # Pizza Shop - Area B : 6 min
g.add_edge(0, 3, 5)     # Pizza Shop - Area C : 5 min
g.add_edge(1, 3, 15)    # Area A - Area C : 15 min
g.add_edge(2, 3, 4)     # Area B - Area C : 4 min
g.add_edge(2, 4, 8)     # Area B - Area D : 8 min
g.add_edge(3, 4, 9)     # Area C - Area D : 9 min

mst, total_time = kruskal(g)
print("Roads selected for pizza delivery (Minimum Spanning Tree):")
for u, v, time in mst:
    print(f"{locations[u]} - {locations[v]} : {time} min")
print("Total delivery time:", total_time, "min")
