@app.route("/health")
def health():
    return jsonify({
        "status": "OK",
        "message": "Notes App is running"
    })