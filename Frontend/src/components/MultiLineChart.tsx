'use client';

import { LineChart, Line, XAxis, YAxis } from "recharts";


export default function MultiLineChart({data}){

    return (
        <LineChart width={500} height={250} data={data}>
            <Line dataKey={"co2"}></Line>
            <Line dataKey={"humidity"}></Line>
            <Line dataKey={"temperature"}></Line>
            <XAxis dataKey="time"></XAxis>
            <YAxis></YAxis>
        </LineChart>
    );
}