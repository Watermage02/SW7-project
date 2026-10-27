'use client';

import { AreaChart, Area } from "recharts";
import { LineChart, Line, XAxis, YAxis } from "recharts";


export default function AreaChartComponent( {data, dataKey}){

    return (
        <LineChart width={500} height={250} data={data}>
            <Line dataKey={dataKey}></Line>
            <XAxis dataKey="time"></XAxis>
            <YAxis dataKey={dataKey}></YAxis>
        </LineChart>
    );
}