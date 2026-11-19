# used as souce of Get method: https://dzone.com/articles/build-simple-api-with-python-flask-and-sql
# used as source for postclassRooms method: https://www.youtube.com/watch?v=UqH77WhRLH0&list=PLbeGXTt3IOd9EBRS930ls8RaFYQeNyUgz&index=3

from flask import Blueprint, jsonify
from flask import jsonify, request
from app.db import get_db_connection
from flask_jwt_extended import jwt_required, get_jwt_identity

classrooms_bp = Blueprint("classrooms", __name__)

@classrooms_bp.route("/classRooms", methods=["GET"])
@jwt_required()
def get_classRooms():
    get_jwt_identity()
    conn = get_db_connection()
    getCursor = conn.cursor()
    getCursor.execute("SELECT id, classroom_name FROM classroom")
    rows = getCursor.fetchall()
    conn.close()
    # Convert the query result, and puts it into a dictonary
    classRooms = []
    for row in rows:
        classRooms.append({"id": row[0], "name": row[1]})
    return jsonify(classRooms)

@classrooms_bp.route("/classRooms", methods=["POST"])
def create_classRoom():
   conn = get_db_connection()
   postCursor = conn.cursor() 
   data = request.get_json()
   name = data.get("name")
   if not name:
      return jsonify({"error": "The room needs to have a name"}), 400
   
   postCursor.execute(
    "INSERT INTO classroom (classroom_name) VALUES (%s) RETURNING id, classroom_name",
    (data["name"],)
   )
   conn.commit()
   new_id = postCursor.lastrowid
   conn.close()
   new_classRoom = {"id": new_id, "name": name}
   return jsonify({"message": "classRooms added", "classRooms": new_classRoom}), 201