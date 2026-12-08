from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required
from app.db import get_db_connection
from app.forecasting.test_csv_forecasting import call_forcast
from app.auth_helper import is_ad, is_backend

forecasting_bp = Blueprint("forecasting", __name__)

@forecasting_bp.route("/forecasting", methods=["GET"])
@jwt_required()
def get_forecast():
   get_jwt_identity()
   if not is_backend():
      return jsonify({"msg": "Forbidden: Backend required"}), 403
   classroomname = request.args.get("classroomname")
   requestedForecastingTime = request.args.get("requestedForecastingTime", type=int)
   forecast = call_forcast(classroomname,requestedForecastingTime)
   return jsonify({"message": "Forecast request received","forecast": forecast}), 200



@forecasting_bp.route("/forecasting", methods=["POST"])
@jwt_required()
def create_forecast():
   get_jwt_identity()
   if not is_backend():
      return jsonify({"msg": "Forbidden: Backend required"}), 403
   conn = get_db_connection()
   postCursor = conn.cursor() 
   data = request.get_json()
   if not data["userid"] or not data["classroomid"] or not data["requesttstamp"]:
      return jsonify({"error": "The forecast needs to have a user_id or a classroom_id or a request_tstamp"}), 400

   postCursor.execute(
    "INSERT INTO forecasts (user_id,classroom_id,request_tstamp,co2,temperature,humidity) VALUES (%s,%s,%s,%s,%s,%s)",
    (data["userid"],data["classroomid"],data["requesttstamp"],data["co2"],data["temperature"],data["humidity"])
   )
   conn.commit()
   new_id = postCursor.lastrowid
   conn.close()
   new_forecast= {"id": new_id, "user_id": data["userid"], "classroom_id": data["classroomid"], "request_tstamp": data["requesttstamp"], "co2": data["co2"], "temperature": data["temperature"], "humidity": data["humidity"]}
   return jsonify({"message": "Forecast added", "forecast": new_forecast}), 201