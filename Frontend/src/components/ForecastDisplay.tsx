import { getForecasts } from "../api/api";
import { useState } from "react";

function ForecastDashboard() { 

    //Device, date and room should automatically be chosen based on the current page. 
    //Will be updated once i get this version to work.
    const [room, setRoom] = useState("Classroom");
    const [date, setDate] = useState("Date");
    const [time, setTime] = useState("Time");
    const [device, setDevice] = useState("Device");

    const [forecasts, setForecasts] = useState([]);

    
    async function handleGetForecasts() {

        try {
            const data = await getForecasts(
                room,
                date,
                time,
                device
            );

            setForecasts(data);

        } catch (error) {
            console.error(error);
        }
    }

    return (

        <div>
            <h1 className="forecastTitle">Forecasts</h1>

            <div className="forecastFormContainer">
                <select
                    value={room}
                    onChange={(e) => setRoom(e.target.value)}
                >
                    <option value="classroom_1">Classroom 1</option>
                    <option value="classroom_2">Group room</option>
                </select>

                <input
                    type="date"
                    value={date}
                    onChange={(e) => setDate(e.target.value)}
                />

                <input
                    type="time"
                    value={time}
                    onChange={(e) => setTime(e.target.value)}
                />

                <select
                    value={device}
                    onChange={(e) => setDevice(e.target.value)}
                >
                    <option value="1">Device 1</option>
                    <option value="2">Device 2</option>
                </select>

            </div>

            <div className="forecastButtonContainer">
                <button onClick={handleGetForecasts}>
                    Get Forecasts
                </button>
            </div>

            <line></line>

            <div className="forecastResultContainer">
                {forecasts.map((forecast, index) => (
                    <div key={index}>
                        <p>CO2: {forecast.co2}</p>
                        <p>Temperature: {forecast.temperature}</p>
                        <p>Humidity: {forecast.humidity}</p>
                    </div>
                ))}
            </div>

        </div>
    );
}

export default ForecastDashboard;