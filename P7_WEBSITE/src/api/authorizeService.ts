// Local test only: Vite embeds VITE_* values in browser code. Do not deploy
// this setup with real credentials.
const CLIENT_ID = import.meta.env.VITE_CLIENT_ID;
const CLIENT_SECRET = import.meta.env.VITE_CLIENT_SECRET;

const API_URL = "http://130.225.39.95:5000";

if (!CLIENT_ID || !CLIENT_SECRET) {
    throw new Error("Missing API credentials");
}

export async function authorize() {

    const response = await fetch(`${API_URL}/auth/token`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            client_id: CLIENT_ID,
            client_secret: CLIENT_SECRET
        })
    });

    if (!response.ok) {
        const detail = await response.text();
        throw new Error(`Authentication failed (${response.status}): ${detail}`);
    }

    return await response.json();
}
