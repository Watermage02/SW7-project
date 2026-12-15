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
    saveValues: () => void;
    isLive: () => boolean;
};

function Header({
    room,
    setRoom,
    date,
    setDate,
    saveValues,
    isLive
}: HeaderProps) {

    if (isLive() == true) {
        return (
            <header className="header">
                <h1>Air Quality</h1>

                <div className ="headerSection">
                    <div className="liveStatus">
                        <span className="liveCircle" aria-hidden="true" />
                        <h2>LIVE DATA</h2>
                    </div>
                    <nav className="Navigation">
                        <div className="SelectionContainer">
                            <select
                                value={room}
                                onChange={(e) => setRoom(e.target.value)}
                            >
                                <option value="2.2.120">2.2.120</option>
                                <option value="2.3.048">2.3.048</option>
                                <option value="2.3.124">2.3.124</option>
                                <option value="2.1.006">2.1.006</option>
                                <option value="2.2.56">2.2.56</option>
                            </select>
                            <input
                                type="date"
                                value={date}
                                onChange={(e) => setDate(e.target.value)}
                            />
                            <button onClick={saveValues}>
                                Save values
                            </button>
                        </div>
                    </nav>
                </div>
            </header>
        );
    } else {
        return (
            <header className="header">
                <h1>Air Quality</h1>
                <div className ="headerSection"> 
                    <nav className="Navigation">
                        <div className="SelectionContainer">
                            <select
                                value={room}
                                onChange={(e) => setRoom(e.target.value)}
                            >
                                <option value="2.2.120">2.2.120</option>
                                <option value="2.3.048">2.3.048</option>
                                <option value="2.3.124">2.3.124</option>
                                <option value="2.1.006">2.1.006</option>
                                <option value="2.2.56">2.2.56</option>
                            </select>

                            <input
                                type="date"
                                value={date}
                                onChange={(e) => setDate(e.target.value)}
                            />
                            <button onClick={saveValues}>
                                Save values
                            </button>
                        </div>
                    </nav>
                </div>
            </header>
        );
    }
}

export default Header;
