import AreaChart from "./components/AreaChart";
import MultiLineChart from "./components/MultiLineChart";
import {getMeasurementsByDateAndClassnameFromApi}  from "./service/measurementService.ts";

import { useEffect, useState } from "react";
import "./App.css"

export default function Charts({ room, date, device}) {
    const [sensorData, setSensorData] = useState([]);

    /*
    useEffect(() => {
        async function getData() {
            const res = await fetch("/data.json");
            const data = await res.json();
            setSensorData(data);
        }
        getData();
    }, []); */
    
    useEffect(() => {
        if (!room || !date) return;

        let cancelled = false;
        async function handleGetMeasurements() {
            try {
                const data = await getMeasurementsByDateAndClassnameFromApi(date, room);
                if (!cancelled) setSensorData(data ?? []);
            } catch (error) {
                console.error("Could not load measurements:", error);
            }
        }

        handleGetMeasurements();
        return () => { cancelled = true; };
    }, [room, date]);


    return (
        <main className='dashboardContainer'>
            <div className="chartContainer">
                <GridItem title="CO2">
                    <AreaChart data={sensorData} dataKey="co2"></AreaChart> 
                </GridItem>
                <GridItem title="Humidity">
                    <AreaChart data={sensorData} dataKey="humidity"></AreaChart>
                </GridItem>
                <GridItem title="Temperature">
                    <AreaChart data={sensorData} dataKey="temperature"></AreaChart>
                </GridItem>
                <GridItem title="OverAll">
                    <MultiLineChart data={sensorData}></MultiLineChart>
                </GridItem>
            </div>
        </main>
    )
}

function GridItem({ title, children }) {
    return (
        <div className='gridItem'>
            <h3>{title}</h3>
            {children}
        </div>
    );
}
