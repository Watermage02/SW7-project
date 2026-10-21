'use client';

import { AreaChart, Area } from "recharts";

const fakeData = [
    {co2: '200'},
    {co2: '300'},
    {co2: '400'},
    {co2: '200'},
    {co2: '400'},
    {co2: '200'},
    {co2: '200'},
    {co2: '100'},
    {co2: '200'},
];

const AreaChartComponent = () => {
    return <AreaChart width={200} height={100} data={fakeData}>
        <Area dataKey={"co2"}></Area>
    </AreaChart>
};

export default AreaChartComponent;