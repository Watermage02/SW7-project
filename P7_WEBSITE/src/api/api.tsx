//import { getAccessToken } from './tokenService';

const API_URL = "http://130.225.39.95:5000";

export async function getForecasts(className: string, minutes: number) {

    //const token = await getAccessToken();

    console.log("Getting forecasts");

    const response = await fetch(`${API_URL}/forecasting?classroomname=${className}&requestedForecastingTime=${minutes}`, {
        method: "GET"
/*        ,
        headers: {
            "Accept": "application/json",
            "Authorization": `Bearer ${token}`
        }
            */
    });

    if (!response.ok) {
        throw new Error("Could not retrieve forecasts");
    }

    return await response.json();
}

export async function login(username, password) {
    const response = await fetch(`${API_URL}/login`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            username: username,
            password: password
        })
    });

    if (!response.ok) {
        throw new Error("Login failed");
    }

    return await response.json();
}

export async function getFullDayDataByDate(room, date, device) {

    const response = await fetch(`${API_URL}/measurements`, {     
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            room: room,
            date: date,
            device: device
        })
    });

    if (!response.ok) {
        throw new Error("Could not retrieve data");
    }

    return await response.json();
}
