# used as souce of Get method: https://dzone.com/articles/build-simple-api-with-python-flask-and-sql
# used as source for postmeasurements method: https://medium.com/@atacanymc/building-a-file-upload-api-with-flask-931c6b1a81b3

import os
from flask import jsonify, request, Blueprint, current_app
import pandas as pd
from werkzeug.utils import secure_filename
from psycopg2.extras import execute_values
from pathlib import Path
from app.db import get_db_connection
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.auth_helper import is_ad, is_backend

measurements_bp = Blueprint("measurements", __name__)

UPLOAD_FOLDER = Path(__file__).resolve().parents[2] / "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
ALLOWED_EXTENSIONS = {'csv'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@measurements_bp.route("/measurements/by_class", methods=["GET"])
@jwt_required()
def get_measurements():
    get_jwt_identity()
    if not is_backend():
        return jsonify({"msg": "Forbidden: Backend required"}), 403
    conn = get_db_connection()
    getCursor = conn.cursor() 
    classroomname = request.args.get("classroomname")
    if not classroomname:
        return jsonify({
            "error": "Please provide a classroom name"
        }), 400
    getCursor.execute(
                """
                SELECT m.id,m.device_id,m.classroom_id,m.time,m.co2,m.temperature,m.humidity FROM measurement m 
                join classroom c on m.classroom_id = c.id
                where c.classroom_name = %s
                """,
                (classroomname,))
    rows = getCursor.fetchall()
    conn.close()
    measurements = []
    for row in rows:
        measurements.append({"id": row[0], "device_id": row[1], "classroom_id": row[2], "time": row[3], "co2": row[4], "temperature": row[5],"humidity": row[6]})
    return jsonify(measurements)

@measurements_bp.route("/measurements/by_class_and_date", methods=["GET"])
@jwt_required()
def get_measurements_by_class_and_date():
    get_jwt_identity()
    if not is_backend():
        return jsonify({"msg": "Forbidden: Backend required"}), 403
    conn = get_db_connection()
    getCursor = conn.cursor() 
    classroomname = request.args.get("classroomname")
    date = request.args.get("date")
    if not classroomname:
        return jsonify({
            "error": "Please provide a classroom name"
        }), 400
    if not date:
        return jsonify({
            "error": "Please provide a date"
        }), 400
    getCursor.execute(
                """
                SELECT m.id,m.device_id,m.classroom_id,m.time,m.co2,m.temperature,m.humidity FROM measurement m 
                join classroom c on m.classroom_id = c.id
                where c.classroom_name = %s
                AND m.time >= %s::date
                AND m.time < (%s::date + INTERVAL '1 day')
                ORDER BY m.time
                """,
                (classroomname, date, date))
    rows = getCursor.fetchall()
    conn.close()
    measurements = []
    for row in rows:
        measurements.append({"id": row[0], "device_id": row[1], "classroom_id": row[2], "time": row[3], "co2": row[4], "temperature": row[5],"humidity": row[6]})
    return jsonify(measurements)

@measurements_bp.route("/measurements/by_date", methods=["GET"])
@jwt_required()
def get_measurements_by_date():
    get_jwt_identity()
    if not is_backend():
        return jsonify({"msg": "Forbidden: Backend required"}), 403
    date = request.args.get("date")
    if not date:
        return jsonify({
            "error": "Please provide a date, e.g. ?date=2026-10-19"
        }), 400
    
    conn = get_db_connection()
    getCursor = conn.cursor() 
    getCursor.execute(
                """
                SELECT m.id,m.device_id,m.classroom_id,m.time,m.co2,m.temperature,m.humidity
                FROM measurement m
                WHERE m.time >= %s::date
                  AND m.time < (%s::date + INTERVAL '1 day')
                ORDER BY m.time
                """,
                (date, date)
            )
    rows = getCursor.fetchall()
    conn.close()
    measurements = []
    for row in rows:
        measurements.append({"id": row[0], "co2": row[1], "temp": row[2], "humidity": row[3], "time": row[4], "roomid": row[5]})
    return jsonify(measurements)

@measurements_bp.route("/measurements/csv", methods=["POST"])
@jwt_required()
def create_measurementfromcsv():
    get_jwt_identity()
    if not is_ad():
        return jsonify({"msg": "Forbidden: AD required"}), 403
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)

    conn = get_db_connection()
    data = pd.read_csv(file_path)

    columns = ["device_id","classroom_id","time","co2","temperature","humidity"]
    records = list(data[columns].itertuples(index=False, name=None))

    try:
        with conn.cursor() as measurementCursor:
            measurementCursor.execute(
                """
                SELECT id
                FROM classroom
                WHERE classroom_name = %s
                """,(str(records[0][1]),)# Assume that each csv file is only from one classroom
            )
            classroomid = measurementCursor.fetchone()
            if classroomid is not None:
                classroomid = classroomid[0]
            else:
                return jsonify({
                    "message": "classroom does not excits in the database",
                }), 400
            
            # adding the classroom ide from the previous query to each measuments
            records_classroomid = [
                (record[0], classroomid, *record[2:])
                for record in records
            ]
            execute_values(
                measurementCursor,
                """
                INSERT INTO measurement (device_id,classroom_id,time,co2,temperature,humidity)
                VALUES %s
                ON CONFLICT DO NOTHING 
                """,
                records_classroomid
            )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
    return jsonify({
        "message": "records uploaded successfully",
        "filename": filename
    }), 201

@measurements_bp.route("/measurements", methods=["POST"])
@jwt_required()
def create_measurement():
    get_jwt_identity()
    if not is_ad():
        return jsonify({"msg": "Forbidden: AD required"}), 403
    conn = get_db_connection()
    data = request.get_json(silent=True) # 'silent=True' means flask returns None if JSON is invalid, instead of raising a parsing error.

    if not data:
        return jsonify({"error": "No Data, you must provide a measurement data"}), 400

    device_id = data.get("device_id")
    classroom_id = data.get("classroom_id")
    time = data.get("time")
    co2 = data.get("co2")
    temperature = data.get("temperature")
    humidity = data.get("humidity")

    try:
        with conn.cursor() as measurementCursor:
            measurementCursor.execute(
                """
                SELECT id
                FROM classroom
                WHERE classroom_name = %s
                """,(classroom_id,)# Assume that each csv file is only from one classroom
            )
            classroomid = measurementCursor.fetchone()
            if classroomid is not None:
                classroomid = classroomid[0]
            else:
                return jsonify({
                    "message": "classroom does not excits in the database",
                }), 400

            measurementCursor.execute(
                """
                INSERT INTO measurement (device_id,classroom_id,time,co2,temperature,humidity)
                VALUES (%s,%s,%s,%s,%s,%s)
                """,
                (device_id,classroomid,time,co2,temperature,humidity)
            )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
    return jsonify({
        "message": "records uploaded successfully",
    }), 201






        