# Experiment 8: Uniform Cost Search
# Python 3 - Standard library only

import heapq
graph={"A":[("B",2),("C",5)],"B":[("C",1),("D",4)],"C":[("D",1)],"D":[]}
def ucs(start,goal):
    pq=[(0,start,[start])]; best={}
    while pq:
        cost,node,path=heapq.heappop(pq)
        if node==goal: return cost,path
        if node in best and best[node]<=cost: continue
        best[node]=cost
        for nxt,w in graph[node]: heapq.heappush(pq,(cost+w,nxt,path+[nxt]))
cost,path=ucs("A","D")
print("UCS MINIMUM-COST ROUTE")
print("Path:", " -> ".join(path)); print("Total cost:",cost)
