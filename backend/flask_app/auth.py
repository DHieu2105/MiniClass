from flask import Blueprint, request, jsonify, session, g
from werkzeug.security import generate_password_hash, check_password_hash
from psycopg.errors import UniqueViolation
from functools import wraps
from . import db

bp = Blueprint("auth", __name__, url_prefix="/auth")

@bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    username = data.get("username")
    password = data.get("password")
    email = data.get("email")

    if not all(
        isinstance(value, str) and value.strip()
        for value in (username, password, email)
    ):
        return jsonify({"message": "Missing data"}), 400

    username = username.strip()
    email = email.strip()

    if len(username) > 50 or len(email) > 255:
        return jsonify({"message": "Invalid length"}), 400

    if len(password) < 8:
        return jsonify({"message": "Password too short"}), 400

    password_hash = generate_password_hash(password)

    conn = db.get_db()

    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO users (username, password_hash, email)
                VALUES (%s, %s, %s)
                returning id, username, email
            """, (username, password_hash, email))
            user = cur.fetchone()

        conn.commit()


    except UniqueViolation:
        conn.rollback()
        return jsonify({"message": "Username or email already exists"}), 400


    return jsonify({"message": "User registered successfully", "user": user}), 201


@bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    
    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    username = data.get("username")
    password = data.get("password")

    if not all(
        isinstance(value, str) and value.strip()
        for value in (username, password)
    ):
        return jsonify({"message": "Missing data"}), 400

    username = username.strip()

    conn = db.get_db()

    with conn.cursor() as cur:
        cur.execute("""
            SELECT id, username, password_hash
            FROM users
            WHERE username = %s
        """, (username.strip(),))
        user = cur.fetchone()

    if user is None or not check_password_hash(user["password_hash"], password):
        return jsonify({"message": "Invalid username or password"}), 401


    session.clear()
    session["user_id"] = user["id"]

    return jsonify({"message": "Login successful", "user": {"id": user["id"], "username": user["username"]}})

@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"message": "Logout successful"})


@bp.before_app_request
def load_logged_in_user():
    user_id = session.get("user_id")

    g.user = None

    if user_id is not None:
        conn = db.get_db()

        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, username, email, role
                FROM users
                WHERE id = %s AND is_active = TRUE
            """, (user_id,))

            g.user = cur.fetchone()

        if g.user is None:
            session.clear()


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if g.user is None:
            return jsonify({
                "message": "Login required"
            }), 401

        return view(*args, **kwargs)

    return wrapped_view

@bp.route("/me")
@login_required
def me():
    return jsonify(g.user)