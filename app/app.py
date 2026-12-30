import os
from flask import Flask, jsonify

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "v1")

@app.route("/")
def index():
    return jsonify({
        "status": "healthy",
        "version": VERSION,
        "message": f"Hello from {VERSION}!"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)