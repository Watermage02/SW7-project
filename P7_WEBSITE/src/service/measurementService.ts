
import { getFullDayDataByDateAndClassroom } from "../api/api";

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


export async function getMeasurementsByDateAndClassnameFromApi(date, room) {

    //2.3.124
    //2026-10-21

    try {
        const classrooms = await getFullDayDataByDateAndClassroom(date , room);

        console.log("measurement says = Classrooms:", classrooms);

        return classrooms;

    } catch (error) {
        console.error("Error retrieving classrooms:", error);
        throw error;
    }
}

