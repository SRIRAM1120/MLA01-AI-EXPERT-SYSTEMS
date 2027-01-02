# Experiment 7: Partially Observable Search Agent
# Python 3 - Standard library only

class Agent:
    def __init__(self): self.belief={"Room A":"unknown","Room B":"unknown","Room C":"unknown"}
    def perceive(self, room, observation): self.belief[room]=observation
    def choose_action(self):
        for room,state in self.belief.items():
            if state=="dirty": return f"Clean {room}"
        for room,state in self.belief.items():
            if state=="unknown": return f"Move to {room} and observe"
        return "All known rooms are clean"
agent=Agent(); agent.perceive("Room A","clean"); agent.perceive("Room B","dirty")
print("BELIEF STATE:",agent.belief)
print("Selected action:",agent.choose_action())
