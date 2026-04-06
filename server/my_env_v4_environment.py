import random

ISSUES = ["memory leak", "db timeout", "cpu overload"]

state = {
    "health": 50,
    "issue": random.choice(ISSUES)
}


def reset_env(issue=None):
    global state

    if issue is None:
        issue = random.choice(ISSUES)

    state = {
        "health": 50,
        "issue": issue
    }

    return state


def step_env(action):
    global state

    correct = False

    if state["issue"] == "memory leak" and action == "restart_service":
        correct = True
    elif state["issue"] == "db timeout" and action == "restart_db":
        correct = True
    elif state["issue"] == "cpu overload" and action == "scale_cpu":
        correct = True

    if correct:
        state["health"] += 30
        state["issue"] = None
        reward = 1.0
    else:
        state["health"] -= 10
        reward = max(0.0, state["health"] / 100)

    state["health"] = max(0, min(100, state["health"]))

    return state, reward