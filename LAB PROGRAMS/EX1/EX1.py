# Experiment 1: Smart Home Intelligent Agent
# Python 3 - Standard library only

def smart_home_agent(temp, light, motion, smoke):
    actions = []
    if smoke: actions += ["ALERT: smoke detected", "Turn on alarm", "Unlock exit doors"]
    if temp > 28: actions.append("Switch ON air conditioner")
    elif temp < 18: actions.append("Switch ON heater")
    else: actions.append("Temperature is comfortable")
    actions.append("Switch ON lights" if motion and light < 300 else "Keep lights OFF")
    actions.append("Security mode: occupied" if motion else "Security mode: away")
    return actions

print("SMART HOME AGENT")
for action in smart_home_agent(30, 120, True, False): print("-", action)
