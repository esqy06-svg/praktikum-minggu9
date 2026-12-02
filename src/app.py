import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({
        "service": "sentra",
        "status": "ok",
        "build": os.getenv("BUILD_ID", "dev")
    })

@app.route('/health')
def health():
    return jsonify(status="ok"), 200

if __name__ == "__main__":
    app.run(
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", "5000"))
    )
