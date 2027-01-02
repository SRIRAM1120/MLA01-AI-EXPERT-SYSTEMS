# Experiment 10: A Star Search
# Python 3 - Standard library only

import heapq
graph={"A":[("B",1),("C",4)],"B":[("D",5),("E",2)],"C":[("E",1)],"D":[],"E":[("D",1)]}
h={"A":4,"B":3,"C":2,"D":0,"E":1}
def astar(start,goal):
    pq=[(h[start],0,start,[start])]; best={}
    while pq:
        f,g,node,path=heapq.heappop(pq)
        if node==goal:return g,path
        if node in best and best[node]<=g:continue
        best[node]=g
        for nxt,w in graph[node]:
            ng=g+w; heapq.heappush(pq,(ng+h[nxt],ng,nxt,path+[nxt]))
cost,path=astar("A","D")
print("A* SEARCH"); print("Optimal path:", " -> ".join(path)); print("Path cost:",cost)
