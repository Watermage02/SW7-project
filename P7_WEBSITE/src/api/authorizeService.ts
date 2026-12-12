import dotenv from 'dotenv';
import path from 'path';

dotenv.config({
    path: path.resolve(process.cwd(), '../.env')
});

const CLIENT_ID = process.env.CLIENT_ID;
const CLIENT_SECRET = process.env.CLIENT_SECRET;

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
            secret: CLIENT_SECRET
        })
    });

    if (!response.ok) {
        throw new Error("Authentication failed");
    }

    return await response.json();
}