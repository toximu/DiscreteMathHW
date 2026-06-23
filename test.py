from main import *

graph1 = Graph(4)
cnt = 0
for i in range(4):
    for j in range(i+1,4):
        graph1.addEdge(cnt, i, j)
        cnt += 1

graph2 = Graph(8)
edge_id = 0

for i in range(4):
    u = i
    v = (i + 1) % 4
    graph2.addEdge(edge_id, u, v)
    edge_id += 1

for i in range(4, 8):
    u = i
    v = i + 1 if i < 7 else 4
    graph2.addEdge(edge_id, u, v)
    edge_id += 1

for i in range(4):
    graph2.addEdge(edge_id, i, i + 4)
    edge_id += 1

dimensions = 6
num_vertices = 2 ** dimensions
edge_id = 0
graph3 = Graph(num_vertices)

for u in range(num_vertices):
    for i in range(dimensions):
        v = u ^ (1 << i)
        if u < v:
            graph3.addEdge(edge_id, u, v)
            edge_id += 1

tests = [("Three nodes clique", graph1), ("Лесенка из двух квадратиков из первого задания", graph2), ("Hypercube!", graph3)]

for (name, graph) in tests:
    print("Test:", name)
    graph.findTree()

    print("Leafs in tree:", sum(1 for i in range(len(graph.nodes)) if graph.isLeaf(graph.nodes[i])))
    print("Taken edges:")
    for edge in graph.edges:
        if edge.isTaken:
            print(edge.num, edge.start, edge.end)
    print()