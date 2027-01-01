
import os
import time

import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)

DATABASE_URL = os.getenv("DATABASE_URL")

def get_db_connection():
    return psycopg2.connect(DATABASE_URL)

def create_table():
    for attempt in range(10):
        try:
            conn = get_db_connection()
            cur = conn.cursor()

            cur.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    id SERIAL PRIMARY KEY,
                    title VARCHAR(200) NOT NULL,
                    content TEXT NOT NULL
                )
            """)

            conn.commit()
            cur.close()
            conn.close()
            print("Database table is ready!")
            return

        except psycopg2.OperationalError:
            print("Waiting for database...")
            time.sleep(3)

    raise RuntimeError("Could not connect to database")

@app.route("/")
def home():
    return "Welcome to Notes App!"

@app.route("/health")
def health():
    return jsonify({"status": "OK"})

@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, title, content FROM notes ORDER BY id")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    notes = [
        {"id": row[0], "title": row[1], "content": row[2]}
        for row in rows
    ]

    return jsonify(notes)

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()

    if not data or not data.get("title") or not data.get("content"):
        return jsonify({"error": "Title and content are required"}), 400

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO notes (title, content) VALUES (%s, %s) RETURNING id",
        (data["title"], data["content"])
    )

    note_id = cur.fetchone()[0]
    conn.commit()

    cur.close()
    conn.close()

    return jsonify({
        "id": note_id,
        "title": data["title"],
        "content": data["content"]
    }), 201

if __name__ == "__main__":
    create_table()
    app.run(host="0.0.0.0", port=5000)
