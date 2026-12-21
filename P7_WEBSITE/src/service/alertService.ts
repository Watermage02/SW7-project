import { getForecasts } from "../api/api";

let co2Threshhold;
let tempThreshhold;
let humidityThreshhold;
let alertStatus;
const alertListeners = new Set<(status: boolean) => void>();

export async function fakeMeasurements(classroomName, minutes) {
    try {
        const measurements = await getForecasts(classroomName, minutes);

        console.log("Service says = forecast:", measurements);

        return measurements;

    } catch (error) {
        console.error("Error retrieving forecast:", error);
    }
}

export function getThreshhold() {
    return {co2Threshhold, tempThreshhold, humidityThreshhold};
}

export function setThreshhold(co2Value, tempValue, humidityValue) {
    co2Threshhold = co2Value;
    tempThreshhold = tempValue;
    humidityThreshhold = humidityValue;
}

export function isAlert(latest){
    console.log("Last measurement : " + latest); 

    if (latest != null &&
        (latest.co2 > co2Threshhold ||
        latest.humidity > humidityThreshhold ||
        latest.temperature > tempThreshhold)
    ) {
        console.log("ALERT ALERT ALERT");
        alertStatus = true;
    } else alertStatus = false;
    alertListeners.forEach((listener) => listener(alertStatus));
}

export function getAlertStatus(){
    return Boolean(alertStatus);
}

export function subscribeToAlertStatus(listener: (status: boolean) => void) {
    alertListeners.add(listener);
    return () => alertListeners.delete(listener);
}
