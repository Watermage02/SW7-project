'use client';

import { AreaChart, Area } from "recharts";
import { LineChart, Line, XAxis, YAxis, Tooltip} from "recharts";


export default function AreaChartComponent( {data, dataKey}){

    return (
        <LineChart width={430} height={250} data={data}>
            <Line dataKey={dataKey}></Line>
            <Tooltip></Tooltip>
            <XAxis dataKey="time"></XAxis>
            <YAxis dataKey={dataKey}></YAxis>
        </LineChart>
    );
}