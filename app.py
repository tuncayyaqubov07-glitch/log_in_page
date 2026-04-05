from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# ---------------------------
# DATABASE YARATMA
# ---------------------------
def init_db():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            password TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

# ---------------------------
# TEST USER ƏLAVƏ ET (1 dəfə)
# ---------------------------
def add_test_user():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    # eyni user təkrar əlavə olunmasın
    cur.execute("SELECT * FROM users WHERE username=?", ("admin",))
    user = cur.fetchone()

    if not user:
        cur.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("admin", "1234")
        )
        conn.commit()

    conn.close()

add_test_user()

# ---------------------------
# LOGIN API
# ---------------------------
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cur.fetchone()
    conn.close()

    if user:
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"message": "Wrong username or password"})

# ---------------------------
# SERVER START
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True)