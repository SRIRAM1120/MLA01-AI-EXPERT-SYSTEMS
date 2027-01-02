# Experiment 5: Breadth First Search
# Python 3 - Standard library only

from collections import deque
graph = {"A":["B","C"],"B":["A","D","E"],"C":["A","F"],"D":["B"],"E":["B","F"],"F":["C","E"]}
def bfs(start, goal):
    q=deque([(start,[start])]); seen={start}
    while q:
        node,path=q.popleft()
        if node==goal: return path
        for nxt in graph[node]:
            if nxt not in seen: seen.add(nxt); q.append((nxt,path+[nxt]))
print("BFS SHORTEST PATH A to F")
print("Path:", " -> ".join(bfs("A","F")))
