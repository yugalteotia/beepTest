from flask import Flask, request, jsonify
from jobfeed.feed import load, search

app = Flask(__name__)

@app.get("/jobs")
def jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    return jsonify(search(load(), city=city, role_contains=q))

if __name__ == "__main__":
    app.run(debug=False)
