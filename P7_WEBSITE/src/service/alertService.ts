import { getForecasts } from "../api/api";

export async function fakeMeasurements(classroomName, minutes) {
    try {
        const measurements = await getForecasts(classroomName, minutes);

        console.log("Service says = forecast:", forecast);

        return measurements;

    } catch (error) {
        console.error("Error retrieving forecast:", error);
    }
}

export function isAlert(measurement){

    console.log("Measurement : " + measurement); 

    if (measurement > 500){
        console.log("ALERT ALERT ALERT");
        return true;
    }
    else return false;
}

