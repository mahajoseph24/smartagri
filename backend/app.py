from flask import Flask, request, jsonify
from flask_cors import CORS
from db import get_connection

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "AgriSafe Backend is running"

@app.route("/add-farmer", methods=["POST"])
def add_farmer():
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO farmers (name, crop, soil, season) VALUES (?, ?, ?, ?)",
        (data["name"], data["crop"], data["soil"], data["season"])
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Farmer added successfully"})

@app.route("/farmers", methods=["GET"])
def get_farmers():
    conn = get_connection()
    farmers = conn.execute("SELECT * FROM farmers").fetchall()
    conn.close()

    return jsonify([dict(row) for row in farmers])

if __name__ == "__main__":
    app.run(debug=True)
