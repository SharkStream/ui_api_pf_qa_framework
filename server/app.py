from flask import Flask, request, jsonify, abort
from functools import wraps
import uuid
import time

app = Flask(__name__)

# Simple in-memory store for issued tokens: token -> expiry
TOKENS = {}
TOKEN_TTL_SECONDS = 60 * 60  # 1 hour

# Hard-coded demo user
DEMO_USER = {
    "username": "admin",
    "password": "password123"
}

# Sample data
ITEMS = [
    {"id": 1, "name": "Item One", "description": "First mock item."},
    {"id": 2, "name": "Item Two", "description": "Second mock item."},
    {"id": 3, "name": "Item Three", "description": "Third mock item."},
]


def issue_token():
    token = uuid.uuid4().hex
    TOKENS[token] = time.time() + TOKEN_TTL_SECONDS
    return token


def is_token_valid(token: str) -> bool:
    if not token:
        return False
    expiry = TOKENS.get(token)
    if not expiry:
        return False
    if time.time() > expiry:
        # expired, remove it
        TOKENS.pop(token, None)
        return False
    return True


def require_auth(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth = request.headers.get("Authorization", "")
        if not auth.startswith("Bearer "):
            return jsonify({"error": "missing or invalid authorization header"}), 401
        token = auth.split(None, 1)[1].strip()
        if not is_token_valid(token):
            return jsonify({"error": "invalid or expired token"}), 401
        return f(*args, **kwargs)

    return wrapper


@app.route("/auth/login", methods=["POST"])
def login():
    if not request.is_json:
        return jsonify({"error": "expected JSON body"}), 400
    body = request.get_json()
    username = body.get("username")
    password = body.get("password")
    if username == DEMO_USER["username"] and password == DEMO_USER["password"]:
        token = issue_token()
        return jsonify({"token": token}), 200
    return jsonify({"error": "invalid credentials"}), 401


@app.route("/get/list", methods=["GET"])
@require_auth
def get_list():
    return jsonify({"items": ITEMS}), 200


@app.route("/get/list/<int:item_id>", methods=["GET"])
@require_auth
def get_item(item_id: int):
    for it in ITEMS:
        if it["id"] == item_id:
            return jsonify(it), 200
    return jsonify({"error": "not found"}), 404


if __name__ == "__main__":
    # Run in debug for development convenience
    app.run(host="0.0.0.0", port=6000, debug=True)
