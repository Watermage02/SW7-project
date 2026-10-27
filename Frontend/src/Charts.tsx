import AreaChart from "./components/AreaChart";
import { useEffect, useState } from "react";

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

    console.log(sensorData);
    console.log("keys : ", Object.keys(sensorData));  
    console.log("Is array? : ", Array.isArray(sensorData));

    return (
        <main className="flex min-h-screen flex-col items-center justify-center px-4 md:pc-8 xl:px-10 py-44">
            <GridItem title="CO2">
                <AreaChart data={sensorData} dataKey="co2"></AreaChart>
            </GridItem>
            <GridItem title="Humidity">
                <AreaChart data={sensorData} dataKey={"humidity"}></AreaChart>
            </GridItem>
            <GridItem title="Temperature">
                <AreaChart data={sensorData} dataKey={"temperature"}></AreaChart>
            </GridItem>
        </main>
    )
}

function GridItem({ title, children }) {
    return (
        <div className="flex flex-col items-center justiy-center p-4 h-[400px]">
            <h3 className="text-2xl font-semibold text-white mb-4">{title}</h3>
            {children}
        </div>
    );
}