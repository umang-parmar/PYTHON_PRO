Practical-4
Aim: Find MST using Greedy methods

4.1 Implement kruskal’s algorithm.
Code:
class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.edges = []

    def add_edge(self, u, v, w):
        self.edges.append((u, v, w))

    def find(self, parent, i):
        if parent[i] == i:
            return i
        return self.find(parent, parent[i])

    def union(self, parent, x, y):
        parent[y] = x

    def kruskal(self):
        self.edges.sort(key=lambda x: x[2])
        parent = []

        for i in range(self.V):
            parent.append(i)

        mst = []
        i = 0
        e = 0

        while e < self.V - 1 and i < len(self.edges):
            u, v, w = self.edges[i]
            i += 1

            x = self.find(parent, u)
            y = self.find(parent, v)

            if x != y:
                mst.append((u, v, w))
                self.union(parent, x, y)
                e += 1

        print("\nEdges in the Minimum Spanning Tree:")
        total = 0
        for u, v, w in mst:
            print(u, "--", v, "=", w)
            total += w

        print("Total weight of MST:", total)


# -------- MAIN PROGRAM --------
v = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

g = Graph(v)

print("Enter edges (u v weight):")
for i in range(e):
    u, v, w = map(int, input().split())
    g.add_edge(u, v, w)

g.kruskal()

Output:

4.2 Implement prim’s algorithm.
Code:
class Graph:

    def __init__(self, edges, nodes, vertexNum):
        self.edges = edges
        self.nodes = nodes
        self.vertexNum = vertexNum
        self.MST = []

    def graphGUI(self):
        i = 0
        cost = 0
        print("\nEdges in MST:\n")
        for s, d, w in self.MST:
            cost += w
            print(f"Edge {i}: ({s} -> {d}) weight: {w}")
            i += 1
        print("\nTotal cost =", cost)
        return cost

    def primsAlgo(self):

        explored = [0] * self.vertexNum
        edgeNum = 0

        explored[0] = True

        while edgeNum < self.vertexNum - 1:

            minimum = 9999
            s = 0
            d = 0

            for i in range(self.vertexNum):
                if explored[i]:
                    for j in range(self.vertexNum):
                        if ((not explored[j]) and self.edges[i][j] != 0):
                            if minimum > self.edges[i][j]:
                                minimum = self.edges[i][j]
                                s = i
                                d = j

            self.MST.append([self.nodes[s], self.nodes[d], self.edges[s][d]])
            explored[d] = True
            edgeNum += 1
        return self.graphGUI()
# ---------------- MAIN PROGRAM ----------------
if __name__ == "__main__":
    n = int(input("Enter number of vertices: "))

    print("\nEnter vertex names:")
    nodes = []
    for i in range(n):
        name = input(f"Vertex {i}: ")
        nodes.append(name)
    print("\nEnter adjacency matrix (enter 0 if no edge):")
    edges = []
    for i in range(n):
        row = list(map(int, input().split()))
        edges.append(row)
    g = Graph(edges=edges, nodes=nodes, vertexNum=n)
    print("\nThe total cost is:", g.primsAlgo()) 

Output:

