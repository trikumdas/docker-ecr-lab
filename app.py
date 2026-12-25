from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    return jsonify(service="sre-health-demo", status="running")


@app.route("/health")
def health():
    return jsonify(status="ok"), 200
