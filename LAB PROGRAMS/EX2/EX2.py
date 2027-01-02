# Experiment 2: Water Jug Problem using State-Space Search
# Python 3 - Standard library only

from collections import deque
def water_jug(a, b, target):
    q = deque([((0, 0), [])]); seen = set()
    while q:
        (x, y), path = q.popleft()
        if (x, y) in seen: continue
        seen.add((x, y)); path = path + [(x, y)]
        if x == target or y == target: return path
        states = [(a,y),(x,b),(0,y),(x,0),(x-min(x,b-y),y+min(x,b-y)),
                  (x+min(y,a-x),y-min(y,a-x))]
        for s in states:
            if s not in seen: q.append((s,path))
    return None
solution = water_jug(4, 3, 2)
print("4-litre and 3-litre jugs; target = 2 litres")
for i, state in enumerate(solution): print(f"Step {i}: Jug A={state[0]}, Jug B={state[1]}")
