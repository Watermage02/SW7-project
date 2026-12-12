import json
from pathlib import Path  
from app.forecasting.arima import forecast_measurements  
from app.forecasting.model_orders import MODEL_ORDERS 
from app.db import get_db_connection


def load_measurements(classroomname): 
    conn = get_db_connection()
    getCursor = conn.cursor() 
    getCursor.execute(
                    """
                    SELECT time, co2, temperature, humidity
                        FROM (
                            SELECT
                                m.time,
                                m.co2,
                                m.temperature,
                                m.humidity
                            FROM measurement m
                            JOIN classroom c
                                ON m.classroom_id = c.id
                            WHERE c.classroom_name = %s
                            ORDER BY m.time DESC
                            LIMIT 1500
                        ) AS latest_measurements
                        ORDER BY time ASC
                    """,
                    (classroomname,))
    rows = getCursor.fetchall()
    conn.close()
    measurements = []
    for row in rows:
        measurements.append({
            "Time": row[0],
            "Co2": row[1],
            "Temperature": row[2],
            "Humidity": row[3]
        })
    return measurements

def call_forcast(classroomname, requestedForecastingTime):  #Simulates a forecast request using the csv readings.
    measurements = load_measurements(classroomname)  
    forecast = forecast_measurements(measurements, MODEL_ORDERS, minutes=requestedForecastingTime)   
    return forecast
