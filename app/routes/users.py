from flask import Blueprint, jsonify, request
from flask import jsonify
from flask_jwt_extended import get_jwt_identity, jwt_required
from app.db import get_db_connection
from app.auth_helper import is_ad, is_backend

users_bp = Blueprint("users", __name__)

@users_bp.route("/users", methods=["GET"])
@jwt_required()
def get_users():
    get_jwt_identity()
    if not is_backend():
        return jsonify({"msg": "Forbidden: Backend required"}), 403
    conn = get_db_connection()
    username = request.args.get("username")
    if not username:
        return jsonify({
            "error": "Please provide a username"
        }), 400
    userCursor = conn.cursor()
    userCursor.execute("SELECT id, username FROM users where username = %s", (username,))
    rows = userCursor.fetchall()
    conn.close()
    users = []
    for row in rows:
        users.append({"id": row[0], "name": row[1]})
    return jsonify(users)

@users_bp.route("/users", methods=["POST"])
@jwt_required()
def create_user():
   get_jwt_identity()
   if not is_backend():
        return jsonify({"msg": "Forbidden: Backend required"}), 403
   conn = get_db_connection()
   postCursor = conn.cursor() 
   data = request.get_json()
   name = data.get("username")
   password = data.get("password")
   if not name or not password:
      return jsonify({"error": "The user needs to have a name and a password"}), 400
   postCursor.execute(
    "INSERT INTO users (username,password) VALUES (%s,%s)",
    (name,password)
   )
   conn.commit()
   new_id = postCursor.lastrowid
   conn.close()
   new_user = {"id": new_id, "name": name}
   return jsonify({"message": "User added", "user": new_user}), 201

@users_bp.route("/users/threshold", methods=["POST"])
@jwt_required()
def create_userthreshold():
   get_jwt_identity()
   if not is_backend():
        return jsonify({"msg": "Forbidden: Backend required"}), 403
   conn = get_db_connection()
   postCursor = conn.cursor() 
   data = request.get_json()
   userid = data.get("userid")
   classroomid = data.get("classroom_id")
   humidity_threshold = data.get("humidity_threshold")
   co2_threshold = data.get("co2_threshold")
   temperature_threshold = data.get("temperature_threshold")
   if not userid or not humidity_threshold or not co2_threshold or not temperature_threshold:
      return jsonify({"error": "The userid, thresholdType or thresholdValue needs to be given"}), 400
   
   postCursor.execute(
    "INSERT INTO users_classrooms (user_id,classroom_id,co2_threshold,temperature_threshold,humidity_threshold) VALUES (%s,%s,%s,%s,%s)",
    (userid,classroomid,co2_threshold,temperature_threshold,humidity_threshold)
   )
   conn.commit()
   new_id = postCursor.lastrowid
   conn.close()
   new_user_classroom = {"id": new_id}
   return jsonify({"message": "userclassroom row added", "user_classroom": new_user_classroom}), 201