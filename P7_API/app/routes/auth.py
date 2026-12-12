# sources used:
# https://werkzeug.palletsprojects.com/en/stable/utils/?utm_source=chatgpt.com#module-werkzeug.security
# https://flask-jwt-extended.readthedocs.io/en/stable/basic_usage.html
# AI for debugging see in code where
from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash
from app.db import get_db_connection

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/auth/token", methods=["POST"])
def get_token():
    data = request.get_json(silent=True) # 'silent=True' means flask returns None if JSON is invalid, instead of raising a parsing error.

    if not data:
        return jsonify({"error": "No Data, you must provide a client id and client secret"}), 400

    client_id = data.get("client_id")
    client_secret = data.get("client_secret")

    if not client_id or not client_secret:
        return jsonify({"error": "Missing client id or client secret"}), 400

    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, secret_hash, is_active
                FROM service_clients
                WHERE client_id = %s
                """,
                (client_id.strip(),),
            )
            client = cur.fetchone()
    finally:
        conn.close()

# got help from AI to fix the following if statement, it was not working before
    if (
        client is None
        or not client[2] # returns true if the client is not active
        or not check_password_hash(client[1], client_secret)
    ):
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_access_token(identity=str(client[0]),additional_claims={"service_client": client_id.strip()})

    return jsonify({
        "access_token": token,
        "token_type": "Bearer",
        "expires_in": 1800
    }), 200