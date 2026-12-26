from flask import Flask, render_template, request, jsonify
import sqlite3
import math

app = Flask(__name__)
DATABASE = "km_tracker.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS kilometers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                km REAL NOT NULL
            )
        """)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_km")
def get_km():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT id, km FROM kilometers ORDER BY km DESC, id DESC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])


@app.route("/add_km", methods=["POST"])
def add_km():
    data = request.get_json(silent=True) or {}
    try:
        km = float(data.get("km"))
        if not math.isfinite(km) or km <= 0:
            raise ValueError
    except (TypeError, ValueError):
        return jsonify({"error": "Enter a valid KM value greater than 0."}), 400

    with get_db() as conn:
        conn.execute("INSERT INTO kilometers (km) VALUES (?)", (km,))
    return jsonify({"message": "KM added successfully"})


@app.route("/delete_km/<int:entry_id>", methods=["DELETE"])
def delete_km(entry_id):
    with get_db() as conn:
        cursor = conn.execute(
            "DELETE FROM kilometers WHERE id = ?", (entry_id,)
        )
        if cursor.rowcount == 0:
            return jsonify({"error": "Entry not found"}), 404
    return jsonify({"message": "Deleted successfully"})


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
