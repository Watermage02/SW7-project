'use client';

import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";
import { getThreshhold } from "../service/alertService.ts";


export default function MultiLineChart({data}){
    const thresholds = getThreshhold();

    return (
        <ResponsiveContainer width="100%" height="100%">
        <LineChart data={data}>

            <Line dataKey="co2" 
                isAnimationActive={false}
                dot={(props) => {
                        const value = props.payload?.co2;
                        const isOverThreshold = value > thresholds.co2Threshhold;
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

            <Line dataKey="humidity" 
                isAnimationActive={false}
                dot={(props) => {
                        const value = props.payload?.humidity;
                        const isOverThreshold = value > thresholds.humidityThreshhold;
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

            <Line dataKey="temperature" 
                isAnimationActive={false}
                dot={(props) => {
                        const value = props.payload?.temperature;
                        const isOverThreshold = value > thresholds.tempThreshhold;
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
            <YAxis/>
        </LineChart>
        </ResponsiveContainer>
    );
}
