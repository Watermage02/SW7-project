import { getForecasts } from "../api/api";

export async function getForecastsFromApi(classroomName, minutes) {
    try {
        const forecast = await getForecasts(classroomName, minutes);

        console.log("Service says = forecast:", forecast);

        return forecast;

    } catch (error) {
        console.error("Error retrieving forecast:", error);
    }
}