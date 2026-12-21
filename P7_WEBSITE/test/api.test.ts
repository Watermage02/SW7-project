import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { getForecasts, getFullDayDataByDateAndClassroom, login } from "../src/api/api";
import { getAccessToken } from "../src/api/tokenService";

vi.mock("../src/api/tokenService", () => ({ getAccessToken: vi.fn() }));

const fetchMock = vi.fn();
const apiUrl = "http://130.225.39.95:5000";

describe("API functions", () => {
    beforeEach(() => {
        vi.stubGlobal("fetch", fetchMock);
        fetchMock.mockReset();
        vi.mocked(getAccessToken).mockReset();
    });

    afterEach(() => vi.unstubAllGlobals());

    it("requests forecast data and parses the response", async () => {
        const data = [{ co2: 700 }];
        fetchMock.mockResolvedValue({ ok: true, json: async () => data });

        await expect(getForecasts("classroom_1", 30)).resolves.toEqual(data);
        expect(fetchMock).toHaveBeenCalledWith(
            `${apiUrl}/forecasting?classroomname=classroom_1&requestedForecastingTime=30`,
            { method: "GET" },
        );
    });

    it("throws when forecast retrieval fails", async () => {
        fetchMock.mockResolvedValue({ ok: false });
        await expect(getForecasts("classroom_1", 30)).rejects.toThrow("Could not retrieve forecasts");
    });

    it("posts login credentials and returns the response", async () => {
        const data = { access_token: "token" };
        fetchMock.mockResolvedValue({ ok: true, json: async () => data });

        await expect(login("user", "secret")).resolves.toEqual(data);
        expect(fetchMock).toHaveBeenCalledWith(`${apiUrl}/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ username: "user", password: "secret" }),
        });
    });

    it("throws when login fails", async () => {
        fetchMock.mockResolvedValue({ ok: false });
        await expect(login("user", "wrong")).rejects.toThrow("Login failed");
    });

    it("requests day measurements with an encoded query and bearer token", async () => {
        const data = [{ co2: 700 }];
        vi.mocked(getAccessToken).mockResolvedValue("abc123");
        fetchMock.mockResolvedValue({ ok: true, json: async () => data });

        await expect(getFullDayDataByDateAndClassroom("2026-01-01", "classroom 1")).resolves.toEqual(data);
        expect(fetchMock).toHaveBeenCalledWith(
            `${apiUrl}/measurements/by_class_and_date?classroomname=classroom+1&date=2026-01-01`,
            { method: "GET", headers: { Accept: "application/json", Authorization: "Bearer abc123" } },
        );
    });

    it("includes the server response when day measurement retrieval fails", async () => {
        vi.mocked(getAccessToken).mockResolvedValue("abc123");
        fetchMock.mockResolvedValue({ ok: false, status: 503, text: async () => "unavailable" });
        await expect(getFullDayDataByDateAndClassroom("2026-01-01", "classroom_1"))
            .rejects.toThrow("Could not retrieve data (503): unavailable");
    });
});
