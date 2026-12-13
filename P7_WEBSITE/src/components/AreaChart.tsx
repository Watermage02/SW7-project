'use client';

import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";
import {getThreshhold}  from "../service/alertService.ts";

export default function AreaChartComponent( {data, dataKey}){
    
    const thresholdList = getThreshhold();

    const co2Threshhold = thresholdList.co2Threshhold;
    const tempThreshold = thresholdList.tempThreshhold;
    const humThreshold = thresholdList.humidityThreshhold;

    return (
        <ResponsiveContainer width="100%" height="100%">
        <LineChart data={data}>
            <Line
                dataKey={dataKey}
                isAnimationActive={false}
                dot={(props) => {
                        const value = props.payload?.[dataKey];
                        const isOverThreshold = (dataKey === "co2" && value > co2Threshhold) ||
                            (dataKey === "temperature" && value > tempThreshold) ||
                            (dataKey === "humidity" && value > humThreshold);
                        if (!isOverThreshold) return null;

                        return (
                            <circle
                                cx={props.cx}
                                cy={props.cy}
                                r={2}
                                fill="red"
                                stroke="red"
                            />
                        );
                    }}
                />
            <Tooltip></Tooltip>
            <XAxis
                dataKey="time"
                label={{ value: "Time", position: "insideBottom", offset: -5 }}
                tickFormatter={(value) =>
                    new Date(value).toLocaleTimeString([], {
                        hour: "2-digit",
                        minute: "2-digit",
                    })
                }
            />
            <YAxis 
                dataKey={dataKey}
                label={{ value: dataKey, angle: -90, position: "insideLeft" }}
            />
        </LineChart>
        </ResponsiveContainer>
    );
}
