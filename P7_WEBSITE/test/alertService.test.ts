import { beforeEach, describe, expect, it, vi } from "vitest";
import { getForecasts } from "../src/api/api";
import {
    fakeMeasurements,
    getAlertStatus,
    getThreshhold,
    isAlert,
    setThreshhold,
    subscribeToAlertStatus,
} from "../src/service/alertService";

vi.mock("../src/api/api", () => ({
    getForecasts: vi.fn(),
}));

describe("alertService", () => {
    beforeEach(() => {
        vi.clearAllMocks();
        vi.spyOn(console, "log").mockImplementation(() => {});
        setThreshhold(850, 30, 60);
        isAlert(null);
    });

    it("stores and returns the configured thresholds", () => {
        setThreshhold(900, 28, 55);

        expect(getThreshhold()).toEqual({
            co2Threshhold: 900,
            tempThreshhold: 28,
            humidityThreshhold: 55,
        });
    });

    it("sets an alert when any measurement exceeds its threshold", () => {
        for (const measurement of [
            { co2: 851, temperature: 20, humidity: 40 },
            { co2: 500, temperature: 30.1, humidity: 40 },
            { co2: 500, temperature: 20, humidity: 60.1 },
        ]) {
            isAlert(measurement);
            expect(getAlertStatus()).toBe(true);
        }
    });

    it("keeps the alert off when values are at or below thresholds or missing", () => {
        isAlert({ co2: 850, temperature: 30, humidity: 60 });
        expect(getAlertStatus()).toBe(false);

        isAlert(null);
        expect(getAlertStatus()).toBe(false);
    });

    it("notifies subscribers and stops notifying after unsubscribe", () => {
        const listener = vi.fn();
        const unsubscribe = subscribeToAlertStatus(listener);

        isAlert({ co2: 900, temperature: 20, humidity: 40 });
        expect(listener).toHaveBeenLastCalledWith(true);

        unsubscribe();
        isAlert(null);
        expect(listener).toHaveBeenCalledTimes(1);
    });

    it("returns forecast measurements from the API", async () => {
        const measurements = [{ co2: 700 }];
        vi.mocked(getForecasts).mockResolvedValue(measurements);

        await expect(fakeMeasurements("classroom_1", 30)).resolves.toEqual(measurements);
        expect(getForecasts).toHaveBeenCalledWith("classroom_1", 30);
    });
});
