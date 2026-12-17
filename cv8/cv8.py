from math import *
from queue import *

G = {
    1 : {2:8, 3:4, 5:2},
    2 : {1:8, 3:5, 4:2, 7:6, 8:7},
    3 : {1:4, 2:5, 6:3, 7:4},
    4 : {2:2, 9:3},
    5 : {1:2, 6:5},
    6 : {3:3, 5:5, 7:5, 8:7, 9:10},
    7 : {2:6, 3:4, 6:5, 8:3},
    8 : {2:7, 6:7, 7:3, 9:1},
    9 : {4:3, 6:10, 8:1}
}


#Node coordinates X, Y
C = {
    1 : [95, 322],
    2 : [272, 331],
    3 : [173, 298],
    4 : [361, 299],
    5 : [82, 242],
    6 : [163, 211],
    7 : [244, 234],
    8 : [333, 225],
    9 : [412, 196]
}


def dijkstra(G, start, end):
    #Dijkstra's algorithm 
    n = len(G)
    
    #Initialize distances and previous nodes
    d = [inf]*(n + 1)
    p = [-1] * (n + 1)
    
    #Initialize the distance to the start node as 0
    d[start] = 0
    
    #Create a priority queue to hold nodes to visit
    PQ = PriorityQueue()
    
    #Add the start node 
    PQ.put((0, start))
    
    #Repeat until the priority queue is empty
    while not PQ.empty():
        
        #Pop the node with the smallest distance du
        du, u = PQ.get()
        
        #Check neighbors
        for v, wuv in G[u].items():
            
            #Relaxation
            if du + wuv < d[v]:
                
                #Actuialize distance 
                d[v] = du + wuv
                
                #Store predecessor
                p[v] = u
                
                #Add to priority queue
                PQ.put((d[v], v))
    
    return d, p


def rec(p, u, v):
    #Back recontruction, path shortenning
    path = []
    
    #Repeat until v == u
    while v != u:
        
        #Add node
        path.append(v)
        
        #Go to predecessor
        v = p[v] 
        
    #Add first node of the path
    path.append(u)
    
    return path
    

#Test Dijkstra's algorithm
start = 1
end = 9

#Call Dijkstra's algorithm
d, p = dijkstra(G, start, end)

#Reconstruct the shortest path
path = rec(p, start, end)

print(path)
