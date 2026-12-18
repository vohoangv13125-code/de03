import os
import sqlite3
import mysql.connector
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

def using_mysql():
    return bool(os.getenv("DB_HOST"))

def get_connection():
    if using_mysql():
        return mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

    conn = sqlite3.connect("users.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM user"
    ).fetchone()[0]

    if count == 0:
        conn.executemany(
            "INSERT INTO user(name) VALUES (?)",
            [("Nguyen Van A",), ("Tran Van B",)]
        )

    conn.commit()
    return conn

@app.route("/")
def index():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, name FROM `user` ORDER BY id")
    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("index.html", users=users)


@app.post("/add")
def add_user():
    name = request.form.get("name", "").strip()

    if name:
        conn = get_connection()
        cursor = conn.cursor()

        if using_mysql():
            cursor.execute(
                "INSERT INTO `user` (name) VALUES (%s)",
                (name,)
            )
        else:
            cursor.execute(
                "INSERT INTO user (name) VALUES (?)",
                (name,)
            )

        conn.commit()
        cursor.close()
        conn.close()

    return redirect("/")