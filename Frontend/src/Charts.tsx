import AreaChart from "./components/AreaChart";

export default function Charts() {
    return (
        <main className="flex min-h-screen flex-col items-center justify-center px-4 md:pc-8 xl:px-10 py-44">
            <GridItem title="CO2">
                <AreaChart></AreaChart>
            </GridItem>
            <GridItem title="Humidity">
                <AreaChart></AreaChart>
            </GridItem>
            <GridItem title="Temperature">
                <AreaChart></AreaChart>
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