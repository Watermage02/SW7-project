/*
import { getMeasurementsByClassroom } from "../api/api";

//Defining types of how the data objects are going to look

export type Measurement = {
    clientId: number;
    classroomName: string;
    timestamp: string;
    co2: number;
    temperature: number;
    humidity: number;
};

export type DayData = {
    date: string;
    measurements: Measurement[];
};

export type ClassroomData = {
    classroomName: string;
    days: DayData[];
};

export type ClientData = {
    clientId: number;
    classrooms: ClassroomData[];
};

export async function getMeasurementsByClassnameFromApi() {

    console.log("Inside of measurement function");

    try {
        const classrooms = await getMeasurementsByClassroom("2.3.124");

        console.log("measurement says = Classrooms:", classrooms);

    } catch (error) {
        console.error("Error retrieving classrooms:", error);
    }
}

*/