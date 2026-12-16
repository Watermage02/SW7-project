import { beforeEach, describe, expect, it, vi } from "vitest";
import { getForecasts } from "../src/api/api";
import { getForecastsFromApi } from "../src/service/forecastService";

vi.mock("../src/api/api", () => ({
    getForecasts: vi.fn(),
}));

describe("forecastService", () => {
    beforeEach(() => vi.clearAllMocks());

    it("returns forecast data from the API", async () => {
        const forecast = [{ timestamp: "2026-01-01T10:00:00Z", co2: 700 }];
        vi.mocked(getForecasts).mockResolvedValue(forecast);

        await expect(getForecastsFromApi("classroom_1", 60)).resolves.toEqual(forecast);
        expect(getForecasts).toHaveBeenCalledWith("classroom_1", 60);
    });

    it("logs API errors and resolves without data", async () => {
        const error = new Error("network unavailable");
        vi.mocked(getForecasts).mockRejectedValue(error);
        const errorLog = vi.spyOn(console, "error").mockImplementation(() => {});

        await expect(getForecastsFromApi("classroom_1", 60)).resolves.toBeUndefined();
        expect(errorLog).toHaveBeenCalledWith("Error retrieving forecast:", error);
    });
});
