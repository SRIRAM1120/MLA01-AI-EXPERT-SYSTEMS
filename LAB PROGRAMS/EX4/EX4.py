# Experiment 4: Towers of Hanoi using Recursion
# Python 3 - Standard library only

moves = []
def hanoi(n, source, auxiliary, destination):
    if n == 1: moves.append((source, destination)); return
    hanoi(n-1, source, destination, auxiliary)
    moves.append((source, destination))
    hanoi(n-1, auxiliary, source, destination)
hanoi(3, "A", "B", "C")
print("TOWERS OF HANOI - 3 DISKS")
for i, (s,d) in enumerate(moves,1): print(f"Move {i}: {s} -> {d}")
print("Total moves:", len(moves))
