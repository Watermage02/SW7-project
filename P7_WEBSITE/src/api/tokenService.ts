import { authorize } from './authorizeService';

let accessToken: string | null = null;
let tokenExpiry = 0;

export async function getAccessToken(): Promise<string> {

    if (accessToken && Date.now() < tokenExpiry) {
        return accessToken;
    }

    const data = await authorize();

    accessToken = data.access_token;

    //Refresh 60 seconds before expiration. Idk what the actual expiration is. 
    tokenExpiry = Date.now() + (data.expires_in - 60) * 1000; //ACtually måske slet det her fordi ved ikke om den returnerer en Expires_in værdi

    return accessToken;
}