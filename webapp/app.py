from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Flask via nginx!"

@app.route("/users")
def users():
    conn = mysql.connector.connect(
        host="mymysql",
        user="root",
        password="rootpass",
        database="testdb"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users;")
    rows = cursor.fetchall()
    conn.close()
    return jsonify(rows)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)   # <-- important

