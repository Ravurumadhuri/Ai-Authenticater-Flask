from flask import Flask, request, jsonify, session
import mysql.connector
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET", "dev-secret")
CORS(app, supports_credentials=True)

bcrypt = Bcrypt(app)

db = mysql.connector.connect(
    host=os.getenv("DB_HOST", "localhost"),
    user=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD", ""),
    database=os.getenv("DB_NAME", "flask_auth")
)
cursor = db.cursor(dictionary=True)


@app.route('/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username or not email or not password:
        return jsonify({"message": "username, email and password required"}), 400

    hashed = bcrypt.generate_password_hash(password).decode("utf-8")

    cursor.execute(
        "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
        (username, email, hashed)
    )
    db.commit()
    return jsonify({"message": "User registered successfully"}), 201


@app.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"message": "email and password required"}), 400

    cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
    user = cursor.fetchone()

    if user and bcrypt.check_password_hash(user["password"], password):
        session.clear()
        session["user_id"] = user["id"]
        return jsonify({"message": "Login successful", "user": {"id": user["id"], "username": user["username"], "email": user["email"]}})
    else:
        return jsonify({"message": "Invalid credentials!"}), 401


@app.route('/profile', methods=['GET'])
def profile():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"message": "Not logged in"}), 401

    cursor.execute("SELECT id, username, email FROM users WHERE id=%s", (user_id,))
    user = cursor.fetchone()
    return jsonify(user)


@app.route('/delete', methods=['DELETE'])
def delete_account():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"message": "Not logged in"}), 401

    cursor.execute("DELETE FROM users WHERE id=%s", (user_id,))
    db.commit()
    session.clear()
    return jsonify({"message": "Account deleted"})


@app.route('/logout', methods=['GET'])
def logout():
    session.clear()
    return jsonify({"message": "Logged out"})


@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Flask Auth API running"})


if __name__ == "__main__":
    app.run(debug=True)
