import { beforeEach, describe, expect, it, vi } from "vitest";
import { authorize } from "../src/api/authorizeService";

vi.mock("../src/api/authorizeService", () => ({ authorize: vi.fn() }));

describe("tokenService", () => {
    beforeEach(() => {
        vi.mocked(authorize).mockReset();
        vi.resetModules();
    });

    it("fetches and reuses an unexpired access token", async () => {
        vi.useFakeTimers();
        vi.setSystemTime(new Date("2026-01-01T00:00:00Z"));
        vi.mocked(authorize).mockResolvedValue({ access_token: "token-1", expires_in: 3600 });

        const { getAccessToken } = await import("../src/api/tokenService");
        await expect(getAccessToken()).resolves.toBe("token-1");
        await expect(getAccessToken()).resolves.toBe("token-1");
        expect(authorize).toHaveBeenCalledTimes(1);
        vi.useRealTimers();
    });

    it("refreshes the token after its cached lifetime expires", async () => {
        vi.useFakeTimers();
        vi.setSystemTime(new Date("2026-01-01T00:00:00Z"));
        vi.mocked(authorize)
            .mockResolvedValueOnce({ access_token: "token-1", expires_in: 61 })
            .mockResolvedValueOnce({ access_token: "token-2", expires_in: 3600 });

        const { getAccessToken } = await import("../src/api/tokenService");
        await expect(getAccessToken()).resolves.toBe("token-1");
        vi.advanceTimersByTime(2000);
        await expect(getAccessToken()).resolves.toBe("token-2");
        expect(authorize).toHaveBeenCalledTimes(2);
        vi.useRealTimers();
    });
});
