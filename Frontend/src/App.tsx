import { useState } from "react";
import Header from "./Header";
import Charts from "./Charts";
import LiveCharts from "./LiveCharts";
import Alert from "./components/Alert";


function App() {

    // Current selections
    const [room, setRoom] = useState("classroom_1");
    const [date, setDate] = useState("");
    const [device, setDevice] = useState("1");
    const [alert, setAlert] = useState(null);

    function showAlert() {
        setAlert({
            message: "Forecast successfully retrieved!",
            type: "success"
        });
    }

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

    function checkIfLive(){
      const currentDate = new Date();
      const localDate = `${currentDate.getFullYear()}-${String(currentDate.getMonth() + 1).padStart(2, "0")}-${String(currentDate.getDate()).padStart(2, "0")}`;

      if (date == localDate) {
        return true;
      }
      return false;
    }

    if(checkIfLive() == true){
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
                isLive={checkIfLive}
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
              isLive={checkIfLive}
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