from flask import Flask, jsonify, render_template

from database import (
    get_alerts,
    get_statistics,
    initialize_database,
)

app = Flask(__name__)
initialize_database()


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/api/alerts")
def alerts():
    return jsonify(get_alerts())


@app.route("/api/statistics")
def statistics():
    return jsonify(get_statistics())


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
    )
