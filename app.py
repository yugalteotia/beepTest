import os
from flask import Flask, request, jsonify, send_from_directory
from jobfeed.feed import load, search

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__)

@app.get("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")

@app.get("/jobs")
def jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    return jsonify(search(load(), city=city, role_contains=q))

if __name__ == "__main__":
    app.run(debug=False)
