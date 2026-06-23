DEBUG = False

class Graph:

    class Edge:
        start: int
        end: int
        num: int
        def __init__(self, num, start, end):
            self.num = num
            self.start = start
            self.end = end
            self.isTaken = False

    class Node:
        num: int
        edges: list[int]
        def __init__(self, num):
            self.num = num
            self.edges = []

    edges: list[Edge]
    nodes: list[Node]
    def __init__(self, n):
        self.edges = []
        self.nodes = [Graph.Node(i) for i in range(n)]

    def isLeaf(self, node : Node) -> bool:
        return sum(1 for num_edge in node.edges if self.edges[num_edge].isTaken) == 1

    def addEdge(self, num, start, end):
        if start == end: return
        if start > end:
            tmp = start
            start = end
            end = tmp
        if end in self.connectedWith(self.nodes[start]):
            self.edges.append(Graph.Edge(num, start, end))
            return
        self.nodes[start].edges.append(len(self.edges))
        self.nodes[end].edges.append(len(self.edges))
        self.edges.append(Graph.Edge(num, start, end))

    def connectedWith(self, node : Node) -> set[int]:
        return {self.edges[node.edges[i]].start + self.edges[node.edges[i]].end - node.num for i in range(len(node.edges))}

    def markStartTree(self):
        found = False
        for node in self.nodes:
            if (len(node.edges) >= 4):
                found = True
                for num_edge in node.edges[:4]:
                    edge = self.edges[num_edge]
                    edge.isTaken = True
                return node.num

        e = self.edges[0]
        node_1 = self.nodes[e.start]
        node_2 = self.nodes[e.end]

        e.isTaken = True
        for num_edge in node_1.edges:
            edge = self.edges[num_edge]
            edge.isTaken = True

        c1 = self.connectedWith(node_1)
        c2 = self.connectedWith(node_2)

        if (len(c1 & c2) != 2):
            good_node : int = 0

            for v in c1:
                cv = self.connectedWith(self.nodes[v])
                if not (cv & c1): good_node = v
                break
            for num_edge in self.nodes[good_node].edges:
                edge = self.edges[num_edge]
                edge.isTaken = True

        return node_1.num

    def inTree(self, node : Node) -> bool:
        return any(self.edges[i].isTaken for i in node.edges)


    def stepOne(self, start_node : Node):
        def dfs(cur : Graph.Node, last_edge : int) -> bool:
            if DEBUG: print(cur.num, ".")
            cnt_edges = 0
            for num_edge in cur.edges: # проверяем на лист
                edge = self.edges[num_edge]
                if edge.isTaken: cnt_edges += 1

            if cnt_edges >= 2: # ищем вершину не из дерева
                for num_edge in cur.edges:
                    edge = self.edges[num_edge]
                    if edge.isTaken: continue
                    num_to = edge.start + edge.end - cur.num
                    if not self.inTree(self.nodes[num_to]):
                        edge.isTaken = True
                        return True

            for num_edge in cur.edges:
                edge = self.edges[num_edge]
                if (not edge.isTaken) or (num_edge == last_edge): continue
                num_to = edge.start + edge.end - cur.num
                if dfs(self.nodes[num_to], num_edge):
                    return True
            return False
        return dfs(start_node, -1)


    def stepTwo(self, start_node : Node) -> bool:
        def dfs(cur : Graph.Node, last_edge : int) -> bool:
            e1 = -1
            e2 = -1
            for num_edge in cur.edges:
                edge = self.edges[num_edge]
                if edge.isTaken: continue
                num_to = edge.start + edge.end - cur.num
                if not self.inTree(self.nodes[num_to]):
                    if e1 == -1: e1 = num_edge
                    elif e2 == -1: e2 = num_edge
                    else: break

            if e1 > -1 and e2 > -1:
                self.edges[e1].isTaken = True
                self.edges[e2].isTaken = True
                return True

            for num_edge in cur.edges:
                edge = self.edges[num_edge]
                if (not edge.isTaken) or (num_edge == last_edge): continue
                num_to = edge.start + edge.end - cur.num
                if dfs(self.nodes[num_to], num_edge):
                    return True
            return False
        return dfs(start_node, -1)

    def stepThree(self, start_node : Node) -> bool:
        def dfs(cur : Graph.Node, last_edge : int) -> bool:
            for num_edge in cur.edges:
                edge = self.edges[num_edge]
                if edge.isTaken: continue
                num_to = edge.start + edge.end - cur.num
                if not self.inTree(self.nodes[num_to]):
                    # проверяем что у нее есть две вершины не из дерева
                    node_to = self.nodes[num_to]
                    e1 = -1
                    e2 = -1
                    for num_edge_to in node_to.edges:
                        edge_from_to = self.edges[num_edge_to]
                        num_from_to = edge_from_to.start + edge_from_to.end - num_to
                        assert(edge_from_to.start == num_from_to or edge_from_to.end == num_from_to)
                        if not self.inTree(self.nodes[num_from_to]):
                            if e1 == -1: e1 = num_edge_to
                            elif e2 == -1: e2 = num_edge_to
                            else: break

                        if e1 > -1 and e2 > -1:
                            self.edges[num_edge_to].isTaken = True
                            self.edges[e1].isTaken = True
                            self.edges[e2].isTaken = True
                            return True

            for num_edge in cur.edges:
                edge = self.edges[num_edge]
                if (not edge.isTaken) or (num_edge == last_edge): continue
                num_to = edge.start + edge.end - cur.num
                if dfs(self.nodes[num_to], num_edge):
                    return True
            return False
        return dfs(start_node, -1)
    def stepFour(self, start_node : Node) -> bool:
        def dfs(cur : Graph.Node, last_edge : int) -> bool:
            for num_edge in cur.edges:
                edge = self.edges[num_edge]
                num_to = edge.start + edge.end - cur.num
                if not self.inTree(self.nodes[num_to]):
                    edge.isTaken = True
                    return True

            for num_edge in cur.edges:
                edge = self.edges[num_edge]
                if (not edge.isTaken) or (num_edge == last_edge): continue
                num_to = edge.start + edge.end - cur.num
                if dfs(self.nodes[num_to], num_edge):
                    return True
            return False
        return dfs(start_node, -1)

    def findTree(self):
        start_node_num = self.markStartTree()
        if DEBUG:
            print("Taken edges:")
            for edge in self.edges:
                if edge.isTaken:
                    print(edge.num, edge.start, edge.end)
        start_node = self.nodes[start_node_num]
        while (True):
            if self.stepOne(start_node):
                continue
            elif self.stepTwo(start_node):
                continue
            elif self.stepThree(start_node):
                continue
            elif self.stepFour(start_node):
                continue
            else: break

