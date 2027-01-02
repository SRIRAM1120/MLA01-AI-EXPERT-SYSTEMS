# Experiment 3: Monkey and Banana Problem
# Python 3 - Standard library only

def monkey_banana():
    actions = ["Monkey walks to the box", "Monkey pushes the box under the bananas",
               "Monkey climbs onto the box", "Monkey grasps the bananas"]
    print("MONKEY AND BANANA PLAN")
    for i, action in enumerate(actions, 1): print(f"{i}. {action}")
    print("Goal achieved: Monkey has the bananas.")
monkey_banana()
