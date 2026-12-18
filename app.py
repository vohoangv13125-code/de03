import os
import sqlite3
import mysql.connector
from flask import Flask, render_template_string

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
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]

    if count == 0:
        conn.executemany(
            "INSERT INTO users(name) VALUES (?)",
            [("Nguyen Van A",), ("Tran Van B",), ("Le Van C",)]
        )
        conn.commit()

    return conn

@app.route("/")
def index():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM users ORDER BY id")
    users = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Quản lý Users</title>
    </head>
    <body>
        <h1>Danh sách Users</h1>

        <table border="1" cellpadding="10">
            <tr>
                <th>ID</th>
                <th>Họ tên</th>
            </tr>

            {% for user in users %}
            <tr>
                <td>{{ user[0] }}</td>
                <td>{{ user[1] }}</td>
            </tr>
            {% endfor %}
        </table>
    </body>
    </html>
    """, users=users)