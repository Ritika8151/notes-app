from flask import Flask, jsonify

app = Flask(__name__)

notes = [
    {"id": 1, "title": "First Note", "content": "My first DevOps project"}
]

@app.route("/")
def home():
    return "Welcome to Notes App!"

@app.route("/notes")
def get_notes():
    return jsonify(notes)

@app.route("/health")
def health():
    return jsonify({"status": "OK"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)