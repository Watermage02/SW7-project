import AreaChart from "./components/AreaChart";
import MultiLineChart from "./components/MultiLineChart";
import ForecastDashboard from "./components/ForecastDisplay";


import { useEffect, useState } from "react";
import "./App.css"

export default function Charts() {
    const [sensorData, setSensorData] = useState([]);

    useEffect(() => {
        async function getData() {
            const res = await fetch("/data.json");
            const data = await res.json();
            setSensorData(data);
        }
        getData();
    }, []);

    return (
        <main className='dashboardContainer'>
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
            <ForecastDashboard>
            </ForecastDashboard>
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