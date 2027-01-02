# Experiment 9: Greedy Best-First Search
# Python 3 - Standard library only

import heapq
graph={"A":["B","C"],"B":["D","E"],"C":["F"],"D":[],"E":["F"],"F":[]}
h={"A":6,"B":4,"C":2,"D":5,"E":1,"F":0}
def greedy(start,goal):
    pq=[(h[start],start,[start])]; seen=set()
    while pq:
        _,node,path=heapq.heappop(pq)
        if node==goal:return path
        if node in seen:continue
        seen.add(node)
        for nxt in graph[node]:
            if nxt not in seen:heapq.heappush(pq,(h[nxt],nxt,path+[nxt]))
print("GREEDY BEST-FIRST SEARCH")
print("Route:", " -> ".join(greedy("A","F")))
