import { getForecasts } from "../api/api";
import { useState } from "react";
import {getForecastsFromApi}  from "../service/forecastService.ts";
import {isAlert}  from "../service/alertService.ts";

function ForecastDashboard() { 

    //Device, date and room should automatically be chosen based on the current page. 
    //Will be updated once i get this version to work.
    const [room, setRoom] = useState("Classroom");
    const [time, setTime] = useState("Time");

    const [forecast, setForecast] = useState(null);
    
    async function handleGetForecasts() {

        try {
            const data = await getForecastsFromApi(room,time);
            setForecast(data.forecast);
        } catch (error) {
            console.error(error);
        }
    }

    if (forecast != null) {
        console.log("Forecast check");
        isAlert(forecast.Co2);
    };

    return (

        <div>
            <h1 className="forecastTitle">Forecasts</h1>

            <div className="forecastFormContainer">
                <select
                    value={room}
                    onChange={(e) => setRoom(e.target.value)}
                >
                                <option value="2.2.120">2.2.120</option>
                                <option value="2.3.048">2.3.048</option>
                                <option value="2.3.124">2.3.124</option>
                                <option value="2.1.006">2.1.006</option>
                                <option value="2.2.56">2.2.56</option>
                </select>

                <input
                    type="number"
                    value={time}
                    onChange={(e) => setTime(e.target.value)}
                />

            </div>

            <div className="forecastButtonContainer">
                <button onClick={handleGetForecasts}>
                    Get Forecasts
                </button>
            </div>

            <div className="lineSeperator">
                <div className = "line"></div>
            </div>

            <div className="forecastResultContainer">
            {forecast && (
                <div>
                    <div className="timeContainer">
                        <p>
                            Time: {new Date(forecast.Time).toLocaleTimeString("en-GB", {
                                hour: "2-digit",
                                minute: "2-digit",
                                second: "2-digit",
                                hour12: false,
                                timeZone: "UTC",
                            })}
                        </p>
                    </div>

                    <div className="co2Container">
                        <p>CO2: {Number(forecast.Co2).toFixed(2)}</p>
                    </div>

                    <div className="tempContainer">
                        <p>Temperature: {Number(forecast.Temperature).toFixed(2)}</p>
                    </div>

                    <div className="humContainer">
                        <p>Humidity: {Number(forecast.Humidity).toFixed(2)}</p>
                    </div>
                </div>
            )}
            </div>

        </div>
    );
}

export default ForecastDashboard;