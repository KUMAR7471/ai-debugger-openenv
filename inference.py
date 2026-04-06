import requests
import os
from models import choose_action, update_q

BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")


def main():
    print("[START]")

    state = requests.post(
        f"{BASE_URL}/reset",
        json={}
    ).json()["observation"]

    for step in range(5):

        # ✅ FIRST define action
        action = choose_action(state)

        # ✅ THEN use it
        response = requests.post(
            f"{BASE_URL}/step",
            json={"action": action}
        ).json()

        reward = response["reward"]

        # RL update
        issue = state.get("issue")
        update_q(issue, action, reward)

        state = response["observation"]

        print(f"[STEP] step={step}, action={action}, reward={reward}, state={state}")

    print("[END]")


if __name__ == "__main__":
    main()