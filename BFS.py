# breadth first search
# go to things and pop off when reach end
# FIFO

class Queue:
    def __init__(self, max_capacity = 64):
        self.max_capacity = max_capacity
        self.length = 0
        self.front = 0
        self.rear = 0
        self.array = [None] * self.max_capacity

    def append(self, item):
        if self.is_full():
            raise Exception("Queue is full")
        
        self.array[self.rear] = item
        self.length += 1
        self.rear += 1

    def serve(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        
        item = self.array[self.front]
        self.array[self.front] = None
        self.length -= 1
        self.front += 1
        return item

    def __len__(self):
        return self.length
    

    def is_empty(self):
        return self.length == 0
    
    def is_full(self):
        return self.rear == len(self.array)

    def clear(self):
        Queue.__init__(self)
        self.front = 0
        self.rear = 0



    '''
    - Begin from vertex A
    - Have a queue for discovered and put source(A) in it
    - While discovered not empty:
        - serve from discovered to visited
        - for each edge <u, v> where u is the served
            - if vertex v is not discovered or visited, add to discovered queue
            - add flag self.discovered = True to vertex v
    '''


class Graph:

    # adjacency list
    def __init__(self, V): # where V is a list of vertex IDs
        self.vertices = [None] * len(V)
        for i in range(len(V)):
            self.vertices[i] = Vertex(V[i])

    # # adjacency matrix
    # def __init__(self, V):
    #     self.matrix = [None] * len(V)
    #     for i in range(len(V)):
    #         self.matrix[i] = [None] * len(V)

    def __str__(self):
        return_str = ""
        for vertex in self.vertices:
            return_str = return_str + "Vertex " + str(vertex) +"\n"
        return return_str
    
    def bfs(self, source):
        """
        function for BFS starting from source
        """
        return_bfs = []
        discovered = Queue()
        discovered.append(source)
        source.added_to_q()      # source has been discovered, adding it to queue
        while not discovered.is_empty():
            # serve from queue
            u = discovered.serve()
            u.visit_node()        # means have visited
            return_bfs.append(u)
            # for each edge <u, v>
            for edge in u.edges:
                v = edge.v
                if not v.discovered and not v.visited:
                    v.added_to_q()    # v has been discovered, adding it to queue
                    discovered.append(v)
        return return_bfs

class Vertex:
    def __init__(self, id):
        self.edges = []
        self.id = id
        # for traversal
        self.discovered = False
        self.visited = False

    def __str__(self):
        return_str = str(self.id)
        return return_str
    
    def added_to_q(self):
        self.discovered = True

    def visit_node(self):
        self.visited = True

class Edge:
    def __init__(self, u, v, w):
        self.u = u
        self.v = v
        self.w = w


# ...existing code...
if __name__ == "__main__":
    # simple in-file test for bfs order
    g = Graph([0, 1, 2, 3, 4])
    v = g.vertices

    # construct edges:
    # 0 -> 1, 0 -> 2
    # 1 -> 3
    # 2 -> 4
    v[0].edges.append(Edge(v[0], v[1], 1))
    v[0].edges.append(Edge(v[0], v[2], 1))
    v[1].edges.append(Edge(v[1], v[3], 1))
    v[2].edges.append(Edge(v[2], v[4], 1))

    result = g.bfs(v[0])
    ids = [node.id for node in result]
    expected = [0, 1, 2, 3, 4]

    try:
        assert ids == expected, f"BFS order {ids} != expected {expected}"
        print("BFS test PASSED:", ids)
    except AssertionError as e:
        print("BFS test FAILED:", e)
        raise