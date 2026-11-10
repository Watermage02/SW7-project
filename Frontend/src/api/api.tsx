const API_URL = "http://localhost:8080";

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

export async function getForecasts(room, date, time, device) {

    const response = await fetch(`${API_URL}/forecasts}`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            room: room,
            date: date,
            time: time,
            device: device
        })
    });

    if (!response.ok) {
        throw new Error("Could not retrieve forecasts");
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
