ACTION_TO_CMD = {
    "Light": "100",
    "Fan":   "010",
    "Pump":  "001"
}

def get_command(action):
    return ACTION_TO_CMD.get(action)
