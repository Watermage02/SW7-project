import "./App.css";
//import { getClassRooms } from "./api/api";
//import {serviceTest}  from "./service/classRoomService.ts";
//import {isAlert}  from "./service/alertService.ts";


/*
async function fetchClassRooms() {
    const classrooms = await getClassRooms();
    console.log("Classroom" + classrooms);
}
*/

//fetchClassRooms();


type HeaderProps = {
    room: string;
    setRoom: React.Dispatch<React.SetStateAction<string>>;
    date: string;
    setDate: React.Dispatch<React.SetStateAction<string>>;
    device: string;
    setDevice: React.Dispatch<React.SetStateAction<string>>;
    saveValues: () => void;
    isLive: () => boolean;
};

function Header({
    room,
    setRoom,
    date,
    setDate,
    device,
    setDevice,
    saveValues,
    isLive
}: HeaderProps) {

    if (isLive() == true) {
        return (
            <header className="header">
                <h1>Air Quality</h1>
    
                <h2>LIVE DATA</h2>
                <nav>
                    <div>
                        <select
                            value={room}
                            onChange={(e) => setRoom(e.target.value)}
                        >
                            <option value="classroom_1">Classroom 1</option>
                            <option value="classroom_2">Group room</option>
                            <option value="2.3.124">2.3.124</option>
                        </select>
    
                        <input
                            type="date"
                            value={date}
                            onChange={(e) => setDate(e.target.value)}
                        />
    
                        <select
                            value={device}
                            onChange={(e) => setDevice(e.target.value)}
                        >
                            <option value="1">Device 1</option>
                            <option value="2">Device 2</option>
                        </select>
    
                        <button onClick={saveValues}>
                            Save values
                        </button>
                    </div>
                </nav>
            </header>
        );
    } else {
        return (
            <header className="header">
                <h1>Air Quality</h1>

                <nav>
                    <div>
                        <select
                            value={room}
                            onChange={(e) => setRoom(e.target.value)}
                        >
                            <option value="classroom_1">Classroom 1</option>
                            <option value="classroom_2">Group room</option>
                            <option value="2.3.124">2.3.124</option>
                        </select>

                        <input
                            type="date"
                            value={date}
                            onChange={(e) => setDate(e.target.value)}
                        />

                        <select
                            value={device}
                            onChange={(e) => setDevice(e.target.value)}
                        >
                            <option value="1">Device 1</option>
                            <option value="2">Device 2</option>
                        </select>

                        <button onClick={saveValues}>
                            Save values
                        </button>
                    </div>
                </nav>
            </header>
        );
    }
}

export default Header;