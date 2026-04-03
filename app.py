from flask import Flask, render_template, request, jsonify
from agent import run_agent

app = Flask(__name__)

# Conversaciones por sesión (en memoria)
conversations = {}


@app.route("/")
def index():
    return render_template("chat.html")


@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    question = data.get("question", "")
    session_id = data.get("session_id", "default")

    if session_id not in conversations:
        conversations[session_id] = []

    try:
        response = run_agent(question, conversations[session_id])
    except Exception as e:
        response = f"Error interno: {str(e)}"

    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
