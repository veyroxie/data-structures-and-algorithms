class Graph:

    # adjacency list
    def __init__(self, V): # where V is a list of vertex IDs
        self.vertices = [None] * len(V)
        for i in range(len(V)):
            self.vertices[i] = Vertex(V[i])
'''
    # adjacency matrix
    def __init__(self, V):
        self.matrix = [None] * len(V)
        for i in range(len(V)):
            self.matrix[i] = [None] * len(V)

    def __str__(self):
        return_str = ""
        for vertex in self.vertices:
            return_str = return_str + "Vertex " + str(vertex) +"\n"
        return return_str
'''

class Vertex:
    def __init__(self, id):
        self.edges = []
        self.id = id

    def __str__(self):
        return_str = str(self.id)
        return return_str

class Edge:
    def __init__(self, u, v, w):
        self.u = u
        self.v = v
        self.w = w


if __name__ == "__main__":
    vertices = [0, 1, 2, 3, 4]
    my_graph = Graph(V=vertices)
    print(my_graph)