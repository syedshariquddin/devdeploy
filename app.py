from flask import Flask, jsonify

app = Flask( __name__ )

# Notes stored in memory
notes = [
    {"id": 1, "text": "Learn Git"},
    {"id": 2, "text": "Learn Docker"}
]


# Route 1: Welcome message
@app.route("/", methods=["GET"])
def home():
    return "Welcome to DevDeploy API!"


# Route 2: Return notes
@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify(notes)


# Route 3: Health check
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
