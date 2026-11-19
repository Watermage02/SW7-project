from flask import Blueprint, jsonify, request
from app.db import get_db_connection
from app.forecasting.test_csv_forecasting import call_forcast

forecasting_bp = Blueprint("forecasting", __name__)

@forecasting_bp.route("/forecasting", methods=["GET"])
def get_forecast():
    classroomname = request.args.get("classroomname")
    requestedForecastingTime = request.args.get("requestedForecastingTime", type=int)
    forecast = call_forcast(classroomname,requestedForecastingTime)
    return jsonify({"message": "Forecast request received","forecast": forecast}), 200



@forecasting_bp.route("/forecasting", methods=["POST"])
def create_forecast():
   conn = get_db_connection()
   postCursor = conn.cursor() 
   data = request.get_json()
   if not data["user_id"] or not data["classroom_id"] or not data["request_tstamp"]:
      return jsonify({"error": "The forecast needs to have a user_id or a classroom_id or a request_tstamp"}), 400

   postCursor.execute(
    "INSERT INTO forecasts (user_id,classroom_id,request_tstamp,co2,temperature,humidity) VALUES (%s,%s,%s,%s,%s,%s)",
    (data["user_id"],data["classroom_id"],data["request_tstamp"],data["co2"],data["temp"],data["humidity"])
   )
   conn.commit()
   new_id = postCursor.lastrowid
   conn.close()
   new_forecast= {"id": new_id, "user_id": data["user_id"], "classroom_id": data["classroom_id"], "request_tstamp": data["request_tstamp"], "co2": data["co2"], "temperature": data["temp"], "humidity": data["humidity"]}
   return jsonify({"message": "Forecast added", "forecast": new_forecast}), 201