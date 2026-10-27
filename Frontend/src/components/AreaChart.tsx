'use client';

import { AreaChart, Area } from "recharts";

export default function AreaChartComponent( {data, dataKey}){

    return (
        <AreaChart width={200} height={100} data={data}>
            <Area dataKey={dataKey}></Area>
        </AreaChart>
    );
}