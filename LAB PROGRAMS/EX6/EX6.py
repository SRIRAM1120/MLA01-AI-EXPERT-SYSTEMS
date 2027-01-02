# Experiment 6: Depth First Search
# Python 3 - Standard library only

graph={"A":["B","C"],"B":["D","E"],"C":["F"],"D":[],"E":["F"],"F":[]}
def dfs(node, visited):
    if node in visited: return
    visited.append(node)
    for nxt in graph[node]: dfs(nxt,visited)
order=[]; dfs("A",order)
print("DFS TRAVERSAL")
print(" -> ".join(order))
