import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import LoginComponent from "../src/components/Login";

afterEach(cleanup);

describe("LoginComponent", () => {
    it("shows the login dialog when rendered", () => {
        render(<LoginComponent />);

        expect(screen.getByRole("dialog", { name: "Login" })).toBeTruthy();
        expect(screen.getByLabelText("Username")).toBeTruthy();
        expect(screen.getByLabelText("Password")).toBeTruthy();
    });

    it("closes when the Login button is pressed", () => {
        render(<LoginComponent />);

        fireEvent.click(screen.getByRole("button", { name: "Login" }));

        expect(screen.queryByRole("dialog", { name: "Login" })).toBeNull();
    });
});
