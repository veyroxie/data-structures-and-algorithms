
class ResidualGraph:

    def __init__(self, graph):
        self.graph = graph
        self.vertices = self.graph.vertices
        self.source = self.vertices[0]
        self.sink = self.vertices[-1]

        for vertice in self.graph.vertices:
            for edge in vertice.edges:
                edge.clear_flow()
                edge.capacity = edge.capacity - edge.flow

    def bfs(self):
        return_bfs = []
        discovered = []
        discovered.append(self.source)
        while len(discovered) > 0:
            u = discovered.pop(0)
            u.visted = True
            return_bfs.append(u)
            for edge in u.edges:
                if edge.capacity > 0:
                    v = edge.v
                    v.previous = u
                    if v == self.sink:
                        for vertex in self.vertices:
                            vertex.discovered = False
                        return_bfs.append(v)
                        discovered = []
                        break
                    if v.discovered == False:
                        discovered.append(v)
                        v.discovered  = True
        return return_bfs

    def has_AugmentingPath(self):
        bfs = self.bfs()
        if bfs[-1] == self.sink:
            return True
        return False

    def get_AugmentingPath(self):
        vertex = self.sink
        path = [vertex]
        while vertex != self.source:
            vertex = vertex.previous #backtrack
            path.append(vertex)
        path.reverse() #reverse the list
        return Path(path)

    def augment_flow(self,path):
        res_cap = path.residual_capacity
        path = path.path
        vertex = path[0]
        for i in range(1, len(path)):
            edge = vertex.get_edge(path[i])
            edge.capacity = edge.capacity - res_cap
            vertex = path[i]

class Path:
    def __init__ (self, path_list):
        self.path = path_list
        self.residual_capacity = 0
        vertex = path_list[0]
        min = float('inf')
        for i in range(1, len(path_list)):
            if vertex.get_edge(path_list[i]).capacity < min:
                min = vertex.get_edge(path_list[i]).capacity
            vertex = path_list[i]
        self.residual_capacity = min

class Vertex:
    def __init__(self,id):
        self.id = id
        self.edges= []
        self.discovered = False
        self.visited = False
        self.previous = 0
    
    def add_edge(self,edge):
        self.edges.append(edge)
    
    def get_edge(self, vertex):
        for edges in self.edges:
            if edges.v == vertex:
                return edges
        return None

class Edge:
    def __init__(self, u, v, flow, capacity): 
        self.u = u
        self.v = v
        self.flow = flow
        self.capacity = capacity

    
    def clear_flow(self):
        self.flow = 0

def ford_fulkerson(graph):

    flow = 0
    residual_network = ResidualGraph(graph)
    while residual_network.has_AugmentingPath():
        path = residual_network.get_AugmentingPath()
        flow += path.residual_capacity
        residual_network.augment_flow(path)
    return flow

