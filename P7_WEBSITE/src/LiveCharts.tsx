import AreaChart from "./components/AreaChart";
import MultiLineChart from "./components/MultiLineChart";
import ForecastDashboard from "./components/ForecastDisplay";
import {getMeasurementsByDateAndClassnameFromApi}  from "./service/measurementService.ts";
import {isAlert}  from "./service/alertService.ts";


import { useEffect, useState } from "react";
import "./App.css"

export default function LiveCharts({ room, date }) {
    const [sensorData, setSensorData] = useState([]);

    useEffect(() => {
        if (!room || !date) return;

        let cancelled = false;
        let refreshTimer: ReturnType<typeof setTimeout>;
        let latest;

        async function handleGetMeasurements() {
            try {
                const data = await getMeasurementsByDateAndClassnameFromApi(date, room);
                if (!cancelled) setSensorData(data ?? []);
                latest = data?.[data.length - 1];
                isAlert(latest);
                console.log("LiveCharts latest value : " + latest);
                console.log("LiveChart alert check")
            } catch (error) {
                console.error("Could not load measurements:", error);
            } finally {
                if (!cancelled) refreshTimer = setTimeout(handleGetMeasurements, 60_000);
            }
        }

        handleGetMeasurements();
        return () => {
            cancelled = true;
            clearTimeout(refreshTimer);
        };
    }, [room, date]);

    return (
        <main className='dashboardContainer'>
            <div className="liveChartContainer">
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

            <div className="forecastContainer"> 
                <ForecastDashboard>
                </ForecastDashboard>
            </div>
        </main>
    )
}

function GridItem({ title, children }) {
    return (
        <div className='gridItem'>
            <h3>{title}</h3>
            <div className="chartFrame">{children}</div>
        </div>
    );
}
