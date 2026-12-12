import { useState } from "react";
import Header from "./Header";
import Charts from "./Charts";
import LiveCharts from "./LiveCharts";


function App() {

    // Current selections
    const [room, setRoom] = useState("classroom_1");
    const [date, setDate] = useState("");
    const [device, setDevice] = useState("1");

    // Saved selections
    const [savedValues, setSavedValues] = useState({
        room: "classroom_1",
        date: "",
        device: "1"
    });

    // Called when Save button is pressed
    function saveValues() {

        setSavedValues({
            room: room,
            date: date,
            device: device
        });
    }

    function checkIfLive(selectedDate: string){
      const currentDate = new Date();
      const localDate = `${currentDate.getFullYear()}-${String(currentDate.getMonth() + 1).padStart(2, "0")}-${String(currentDate.getDate()).padStart(2, "0")}`;

      if (selectedDate === localDate) {
        return true;
      }
      return false;
    }

    // Display and load data only from the last values the user saved.
    const savedSelectionIsLive = checkIfLive(savedValues.date);

    if(savedSelectionIsLive){
      return (
        <div className="primary">

            <Header
                room={room}
                setRoom={setRoom}
                date={date}
                setDate={setDate}
                device={device}
                setDevice={setDevice}
                saveValues={saveValues}
                isLive={() => savedSelectionIsLive}
            />
              <LiveCharts>
              </LiveCharts>
        </div>
    );
  } else {
    return (
      <div className="primary">

          <Header
              room={room}
              setRoom={setRoom}
              date={date}
              setDate={setDate}
              device={device}
              setDevice={setDevice}
              saveValues={saveValues}
                isLive={() => savedSelectionIsLive}
          />
            <Charts
              room={savedValues.room}
              date={savedValues.date}
              device={savedValues.device}
            />
      </div>
    );
  } 
}

export default App;
