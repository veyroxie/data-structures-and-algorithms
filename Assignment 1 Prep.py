"""
Early Implementation Of Djistra for FIT 2004

"""

class Minheap:

    def __init__(self,max_length):
        """
        Function:
            Initialize the array that is the min heap
            Initialize the length with default value of 0
        "Output":
            Creates an Attribute heaparray that represents a min heap
        "Time"  : O(1)
        "Aux"   : O(1)
        """

        self.max_length = max_length
        self.length = 0
        self.arrayHeap = [None] * max_length
        
        
    def __len__ (self) :
        """
        Function:
            Gives the length
        "Output":
            The length of the input
        "Time"  : O(1)
        "Aux"   : O(1)
        """
        return self.length
    
    def __str__(self) -> str:
        return_string = ""
        for element in range (len(self.arrayHeap)):
            return_string = return_string + str(self.arrayHeap[element]) +"\n"
        return return_string
    
    def is_full (self) -> bool:
        return self.length + 1 == len (self.arrayHeap)

    def rise(self, i):
        """
        Rise element at index k to its correct position
        :pre: 1 <= i <= self.length

        Loop Condition where item < self.the_array[i//2]
        to find the smallest element
        """

        item = self.arrayHeap[i]
        while i > 1 and item.distance < self.arrayHeap[i // 2].distance:
            self.arrayHeap[i] = self.arrayHeap[i // 2]
            i = i // 2
        self.arrayHeap[i] = item

    def add(self,vertex):
        """
        This function swaps the elements while rising
        """
        
        
        if self.is_full() == False:
            self.length += 1
            self.arrayHeap[self.length] = vertex
            self.rise(self.length)

    def smallest_child(self, i) :
        """
        Returns the index of i's child with the smallest value

        """

        if 2*i == self.length or self.arrayHeap[2*i].distance < self.arrayHeap[2*i+1].distance:
            print("left")
            
            return 2*i
        else:
            print("right")
            return 2 * i + 1
        

    def sink(self, k):
        """ Make the element at index k sink to the correct position.
            :pre: 1 <= k <= self.length
            :complexity: ???
        """
        item = self.arrayHeap[k]

        while 2 * k <= self.length:
            min_child = self.smallest_child(k)
            if self.arrayHeap[min_child].distance >= item.distance: #
                break
            self.arrayHeap[k] = self.arrayHeap[min_child]
            k = min_child

        self.arrayHeap[k] = item


    def get_min (self):
        """ Remove and return the smallest element from the heap """
        if self.length == 0:
            print("DONE")
        
        min_elem = self.arrayHeap[1]
        self.length -= 1
        if self.length > 0:
            self.arrayHeap[1] = self.arrayHeap[self.length + 1]
            self.sink(1)
        return min_elem
    
    def update(self,i):
        
        while i > 0 :
            parent = (i-1)//2
            if i >= self.max_length-1 or self.arrayHeap[i] == None or self.arrayHeap[parent] == None:
                break
            if self.arrayHeap[i].distance < self.arrayHeap[parent].distance:
                self.arrayHeap[i], self.arrayHeap[parent] = self.arrayHeap[parent], self.arrayHeap[i]
                i = parent
            else:
                return
            
class Graph:

    def __init__(self, V,E):
        """
        Funtion:
            Creates a graph:
            V repersent vertices
            E represent Edges
        """
        #array
        self.vertices = [None] * len(V)
        self.edges = [None] * len(E)

        for i in range (len(V)):
            self.vertices[i] = Vertex(V[i])
            

    def __str__(self):
        return_string = ""
        for vertex in self.vertices:
            return_string = return_string +"Vertex "+str(vertex) + "\n"
        return return_string
    
    def add_edges (self, argv_edges):
        for edge in argv_edges:
            u = edge[0]
            v = edge[1]
            w = edge[2]
            current_edge = Edge(u,v,w)
            current_vertex = self.vertices[u]
            current_vertex.add_edge(current_edge)

    def add_reverse_edges (self, argv_edges):
        for edge in argv_edges:
            v = edge[0]
            u = edge[1]
            w = edge[2]
            current_edge = Edge(u,v,w)
            current_vertex = self.vertices[u]
            current_vertex.add_edge(current_edge)
    
    def dijkstra (self, source, destination):

        discovered = Minheap(len(self.vertices)) 
        discovered.add(self.vertices[source])
        iteration = 1

        while discovered.length > 0:
            #serve from
            print("iteration: "+str(iteration)+ " length: "+str(discovered.length))
            iteration += 1
            u = discovered.get_min()
            print(u)
            u = self.vertices[u.id]
            u.visited = True 
            u.discovered = True
            print(str(u)+"   "+str(u.id))
            print(destination)

            #perform edge relaxation on all adjacent vertices   
            if u.id != destination:
                print("hello")
                for edge in u.edges:
                    v = self.vertices[edge.v]
                    if v.discovered == False:
                        print("discovered: "+str(v))
                        v.discovered = True
                        v.distance = u.distance + edge.w
                        v.previous = u

                        discovered.add(v) 
                        

                    # it is in heap but not yet finalized
                    elif v.visited == False:
                        print("visited: "+str(v))
                        # if i find a shorter route, change it
                        if v.distance > u.distance + edge.w:
                            # update distance
                            v.distance = u.distance + edge.w
                            v.previous = u
                            # update heap
                            discovered.update(v.id)     
        
class Vertex:

    def __init__(self,id):
        """
        Function:
            Creates an vertex as an object.
        "Input":
            id: represents the id of the Vertex
        "Output":
            Created a Veryex object with given attributes
        "Time"  : O(1)
        "Aux"   : O(1)
        Note: This class is inspired DIRECTLY from FIT2004 Lecture Videos
        """
        self.id = id
        #list
        self.edges= []
        #for traversal
        self.discovered = False
        self.visited = False
        # distance
        self.distance = 0
        # for bracktracking / where i was from
        self.previous = None

    def add_edge(self,edge):
        self.edges.append(edge)

    def reverse_edges(self):
        for edge in self.edges:
            edge.u, edge.v = edge.v, edge.u

    def add_reverse_edge(self,edge):
        print(edge)
        reverse_edge = edge
        reverse_edge.u, reverse_edge.v = reverse_edge.v, reverse_edge.u
        print(reverse_edge)
        print("!!!!!!")
        self.edges.append(reverse_edge)
    
    def __str__(self):
        if self.previous == None:
            return_string = "Vertex:"+str(self.id) +" Distance: "+str(self.distance)+" Previous Vertex ID: NONE"
        else:
            return_string = "Vertex:"+str(self.id) +" Distance: "+str(self.distance)+" Previous Vertex ID: "+str(self.previous.id)
        # return_string = return_string + "\n with edges" +str(self.edges)
        return return_string

    # def added_to_queue(self):
    #     self.discovered = True
    
    # def visit_node(self):
    #     self.visied = True

class Edge:
    
    def __init__(self, u, v, w):
        """
        Function description:
        :Input:
            u = Starting point
            v = ending point
            w = weight
        :Output, return or postcondition:

        :Time complexity: 
            O(1)
        :Aux space complexity: 
            O(1)
        """
        self.u = u
        self.v = v
        self.w = w
    
    def __str__(self):
        return_string = str(self.u) + "," + str(self.v) + "," + str(self.w)
        
        return return_string
    



        


if __name__ == "__main__":

    #sort_me = [4,2,2,51,52,5,6,7,9,6]

    # minheap = Minheap(len(sort_me))

    # # Minheap.heapify(sort_me, 10)

    # print (minheap)
    
    # for i in range(len(sort_me)):
    #     minheap.add(sort_me[i])

    # print(minheap)

    # print (minheap.get_min())
    # print(minheap.smallest_child(1))
    # print (minheap.arrayHeap[minheap.smallest_child(1)])
    # total_vertices = [0, 1, 2, 3, 4, 5]
    # edges = []
    # edges.append((3,1,5))       # u = 3, v = 1, w = 5
    # edges.append((1,2,1))
    # edges.append((3,2,5))
    # edges.append((2,3,7))
    # my_graph = Graph(total_vertices ,edges)
    # my_graph.add_edges(edges)
    # my_graph.dijkstra(1, 3)
    # print (my_graph)



    # Example 1
# The roads represented as a list of tuples

# roadcount = [0,1,2,3,4,5,6,7,8]
# roads = [(0,1,4), (1,2,2), (2,3,3), (3,4,1), (1,5,2),
# (5,6,5), (6,3,2), (6,4,3), (1,7,4), (7,8,2),
# (8,7,2), (7,3,2), (8,0,11), (4,3,1), (4,8,10)]
# solulus = [(5,10,0), (6,1,6), (7,5,7), (0,5,2), (8,4,8)]
# my_graph = TreeMap(roads, solulus)
# # my_graph.add_edges(roads)
# # my_graph.add_solulu_start(solulus)
# my_graph.escape(1, [7, 2, 4])

# The solulus represented as a list of tuples



# Creating a TreeMap object based on the given roads


# edges = []

# total_vertices = [0,1,2,3,4,5,6]

# edges.append((0,1,18))
# edges.append((0,2,3))
# edges.append((1,3,14))
# edges.append((2,4,15))
# edges.append((2,5,5))
# edges.append((5,4,5))
# edges.append((4,3,6))
# edges.append((4,1,3))
# edges.append((4,6,5))
# edges.append((5,6,11))
# my_graph = Graph(total_vertices, edges)
# my_graph.add_edges(edges)

# my_graph.dijkstra(0,5)

# for v in my_graph.vertices :
#  print(f'vertex {v.id} distance : {v.distance}')


# edges = []

# total_vertices = [0,1,2,3,4] # s=0 a=1 b=2 c=3 d=4

# #s pointer
# edges.append((0,1,10))
# edges.append((0,3,5))
# #a pointer
# edges.append((1,3,2))
# edges.append((1,2,1))
# #bpointer
# edges.append((2,4,4))

# #cpointer
# edges.append((3,4,2))
# edges.append((3,1,3))
# edges.append((3,2,9))
# #d pointer
# edges.append((4,2,6))
# edges.append((4,0,7))
# my_graph = Graph(total_vertices, edges)
# my_graph.add_edges(edges)

# my_graph.dijkstra(0,4)

# 
    pass