import AreaChart from "./components/AreaChart";
import MultiLineChart from "./components/MultiLineChart";
//import { getReadings } from "../../Backend/router";

import { useEffect, useState } from "react";
import "./App.css"

export default function Charts({ room, date, device}) {
    const [sensorData, setSensorData] = useState([]);

    useEffect(() => {
        async function getData() {
            const res = await fetch("/data.json");
            const data = await res.json();
            setSensorData(data);
        }
        getData();
    }, []);

    /* Importing the data with the backend functions would look a little like this. Then change the "data" and "key" values in the charts below. 

    const start = new Date(`${date}T00:00:00`);
    const end = new Date(`${date}T23:59:59.999`);
    const [readings, partial] = getReadings(room, start, end);
    setSensorData(readings);
    
    */

    console.log(room + " " + date + " " + device)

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