import json
import os
import random

ACTIONS = ["restart_service", "restart_db", "scale_cpu", "do_nothing"]
Q_FILE = "q_table.json"

MODE = "rule"   # rule / rl / llm


# ---------- RULE ----------
def rule_policy(state):
    issue = state.get("issue")

    if issue == "memory leak":
        return "restart_service"
    elif issue == "db timeout":
        return "restart_db"
    elif issue == "cpu overload":
        return "scale_cpu"

    return "do_nothing"


# ---------- RL ----------
def load_q():
    if os.path.exists(Q_FILE):
        with open(Q_FILE, "r") as f:
            return json.load(f)
    return {}


def save_q(Q):
    with open(Q_FILE, "w") as f:
        json.dump(Q, f)


Q = load_q()


def rl_policy(state):
    issue = state.get("issue")

    if issue not in Q:
        return random.choice(ACTIONS)

    return max(Q[issue], key=Q[issue].get)


def update_q(issue, action, reward):
    if issue not in Q:
        Q[issue] = {}

    Q[issue][action] = reward
    save_q(Q)


# ---------- LLM ----------
def llm_policy(state):
    try:
        from openai import OpenAI

        client = OpenAI(
            base_url=os.getenv("API_BASE_URL"),
            api_key=os.getenv("HF_TOKEN")
        )

        prompt = f"""
        System state: {state}
        Choose one action:
        restart_service, restart_db, scale_cpu, do_nothing
        """

        response = client.chat.completions.create(
            model=os.getenv("MODEL_NAME"),
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content.strip()

    except:
        return "do_nothing"


# ---------- MAIN ----------
def choose_action(state):
    if MODE == "rule":
        return rule_policy(state)
    elif MODE == "rl":
        return rl_policy(state)
    elif MODE == "llm":
        return llm_policy(state)

    return "do_nothing"