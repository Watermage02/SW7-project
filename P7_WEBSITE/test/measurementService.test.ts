import { beforeEach, describe, expect, it, vi } from "vitest";
import { getFullDayDataByDateAndClassroom } from "../src/api/api";
import { getMeasurementsByDateAndClassnameFromApi } from "../src/service/measurementService";

vi.mock("../src/api/api", () => ({
    getFullDayDataByDateAndClassroom: vi.fn(),
}));

describe("measurementService", () => {
    beforeEach(() => vi.clearAllMocks());

    it("returns classroom measurements from the API", async () => {
        const measurements = {
            classroomName: "classroom_1",
            days: [{ date: "2026-01-01", measurements: [] }],
        };
        vi.mocked(getFullDayDataByDateAndClassroom).mockResolvedValue(measurements);

        await expect(
            getMeasurementsByDateAndClassnameFromApi("2026-01-01", "classroom_1"),
        ).resolves.toEqual(measurements);
        expect(getFullDayDataByDateAndClassroom).toHaveBeenCalledWith("2026-01-01", "classroom_1");
    });

    it("logs and rethrows API errors", async () => {
        const error = new Error("request failed");
        vi.mocked(getFullDayDataByDateAndClassroom).mockRejectedValue(error);
        const errorLog = vi.spyOn(console, "error").mockImplementation(() => {});

        await expect(
            getMeasurementsByDateAndClassnameFromApi("2026-01-01", "classroom_1"),
        ).rejects.toBe(error);
        expect(errorLog).toHaveBeenCalledWith("Error retrieving classrooms:", error);
    });
});
