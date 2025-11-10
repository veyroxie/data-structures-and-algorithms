
'''
    LIFO so stack based

    - begin from A
    - have a stack for discovered and put source(A) in it
    - while discovered not empty:
        - pop from discovered to visited
        - for each edge <u, v> where u is the served
            - if vertex v is not discovered or visited, add to discovered stack
'''

class Stack:
    def __init__(self, max_capacity = 64):
        self.length = 0
        self.max_capacity = max_capacity
        self.array = [None] * self.max_capacity

    def push(self, item):
        if self.is_full():
            raise Exception("Stack is full")
        
        self.array[self.length] = item
        self.length += 1

    def pop(self):
        if self.is_empty():
            raise Exception("Stack is empty")
        
        self.length -= 1
        return self.array[self.length]

    def peek(self):
        if self.is_empty():
            raise Exception("Stack is empty")
        
        return self.array[self.length - 1]

    def __len__(self):
        return self.length
    
    def is_empty(self):
        return self.length == 0
    
    def is_full(self):
        return self.length == self.max_capacity

    def clear(self):
        self.length = 0

class Graph:
    # adjacency list
    def __init__(self, V): # where V is a list of vertex IDs
        self.vertices = [None] * len(V)
        for i in range(len(V)):
            self.vertices[i] = Vertex(V[i])

    # adjacency matrix
    # def __init__(self, V):
    #     self.matrix = [None] * len(V)
    #     for i in range(len(V)):
    #         self.matrix[i] = [None] * len(V)

    def __str__(self):
        return_str = ""
        for vertex in self.vertices:
            return_str = return_str + "Vertex " + str(vertex) +"\n"
        return return_str
    

    def dfs(self, source):
        """
        Function for DFS starting from source
        """
        return_dfs = []
        discovered = Stack()
        discovered.push(source)
        source.added_to_q()     # mark source as discovered
        while not discovered.is_empty():
            # serve from queue
            u = discovered.pop()
            u.visit_node()        # means have visited
            return_dfs.append(u)
            # for each edge <u, v>
            for edge in u.edges:
                v = edge.v
                if not v.discovered and not v.visited:
                    v.added_to_q()    # v has been discovered, adding it to queue
                    discovered.push(v)
        return return_dfs
    


class Vertex:
    def __init__(self, id):
        self.edges = []
        self.id = id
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


if __name__ == "__main__":
    # simple in-file tests for DFS order
    def reset_vertices(vlist):
        for n in vlist:
            n.discovered = False
            n.visited = False

    # Test 1: small tree (deterministic order given edge append order)
    g = Graph([0, 1, 2, 3, 4])
    v = g.vertices
    v[0].edges.append(Edge(v[0], v[1], 1))
    v[0].edges.append(Edge(v[0], v[2], 1))
    v[1].edges.append(Edge(v[1], v[3], 1))
    v[2].edges.append(Edge(v[2], v[4], 1))

    result = g.dfs(v[0])
    ids = [node.id for node in result]
    # Given edges appended in order: 0->1 then 0->2, stack push makes DFS visit 2 before 1
    expected = [0, 2, 4, 1, 3]
    try:
        assert ids == expected, f"DFS order {ids} != expected {expected}"
        print("DFS test 1 PASSED:", ids)
    except AssertionError as e:
        print("DFS test 1 FAILED:", e)
        raise

    # Test 2: cycle should not loop infinitely (0->1->2->0)
    reset_vertices(v)
    g2 = Graph([0,1,2])
    w = g2.vertices
    w[0].edges.append(Edge(w[0], w[1], 1))
    w[1].edges.append(Edge(w[1], w[2], 1))
    w[2].edges.append(Edge(w[2], w[0], 1))

    result2 = g2.dfs(w[0])
    ids2 = [node.id for node in result2]
    # DFS on this 3-cycle should visit all three nodes once
    expected2 = [0, 2, 1]  # depends on push order; with edges appended as above it's 0,2,1
    try:
        assert set(ids2) == set(expected2) and len(ids2) == 3, f"DFS cycle visit wrong: {ids2}"
        print("DFS test 2 PASSED:", ids2)
    except AssertionError as e:
        print("DFS test 2 FAILED:", e)
        raise