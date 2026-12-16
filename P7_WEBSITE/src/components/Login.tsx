import { useState } from "react";

export default function LoginComponent() {
    const [isOpen, setIsOpen] = useState(true);

    if (!isOpen) return null;

    return (
        <div className="loginOverlay">
            <section className="loginPopup" role="dialog" aria-modal="true" aria-labelledby="loginTitle">
                <h1 id="loginTitle">Login</h1>
                <label htmlFor="loginUsername">Username</label>
                <input id="loginUsername" type="text" autoComplete="username" />
                <label htmlFor="loginPassword">Password</label>
                <input id="loginPassword" type="password" autoComplete="current-password" />
                <button type="button" onClick={() => setIsOpen(false)}>Login</button>
            </section>
        </div>
    );
}
