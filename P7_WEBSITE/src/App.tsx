import { useState } from "react";
import Header from "./Header";
import Charts from "./Charts";
import LiveCharts from "./LiveCharts";
import AlertComponent from "./components/Alerts";
import LoginComponent from "./components/Login";
import {getThreshhold, setThreshhold}  from "./service/alertService.ts";

function App() {

    // Current selections
    const [room, setRoom] = useState("classroom_1");
    const [date, setDate] = useState("");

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

    setThreshhold(1000, 26, 60);

    if(savedSelectionIsLive){
      return (
        <div className="primary">

            <Header
                room={room}
                setRoom={setRoom}
                date={date}
                setDate={setDate}
                saveValues={saveValues}
                isLive={() => savedSelectionIsLive}
            />
              <LiveCharts               
                room={savedValues.room}
                date={savedValues.date}
              />
            <AlertComponent>
            </AlertComponent>

            <LoginComponent />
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
              saveValues={saveValues}
                isLive={() => savedSelectionIsLive}
          />
            <Charts
              room={savedValues.room}
              date={savedValues.date}
            />

            <AlertComponent>
            </AlertComponent>

            <LoginComponent />
      </div>
    );
  } 
}

export default App;
