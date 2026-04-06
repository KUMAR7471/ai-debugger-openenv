from flask import Flask, request, jsonify
from server.my_env_v4_environment import reset_env, step_env

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({"message": "AI Debugger Running"})


@app.route("/reset", methods=["POST"])
def reset():
    data = request.json or {}
    issue = data.get("issue")

    state = reset_env(issue)

    return jsonify({
        "observation": state
    })


@app.route("/step", methods=["POST"])
def step():
    action = request.json.get("action")

    new_state, reward = step_env(action)

    return jsonify({
        "observation": new_state,
        "reward": reward,
        "done": False
    })


@app.route("/state", methods=["GET"])
def get_state():
    return jsonify({
        "observation": reset_env()
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)