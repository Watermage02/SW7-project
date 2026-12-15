import { useEffect, useState } from "react";
import { getAlertStatus, subscribeToAlertStatus } from "../service/alertService.ts";

export default function AlertComponent(){

    const [alertStatus, setAlertStatus] = useState(getAlertStatus);
    const [dismissed, setDismissed] = useState(false);

    useEffect(() => subscribeToAlertStatus((status) => {
        setAlertStatus(status);
        if (status) setDismissed(false);
    }), []);

    function closeAlert(){
        setDismissed(true);
    }

    console.log("Alert status : " + alertStatus + " Dismissed : " + dismissed);
    if(alertStatus && !dismissed) {
        return (
            <div className="alertContainer">
                <div className="alertPopup">
                    <h1 className="alertText"> ALERT </h1>
                    <h2> There has been a breach of defined threshold.</h2>
                    <h2>Ensure proper ventilation in classroom.</h2>
                    <button onClick={closeAlert}> Close Alert </button>
                </div>
            </div>
        );
        
    }
    return null;

}
