import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { describe, expect, it, vi } from "vitest";
import { AuthContext, type AuthContextValue } from "../../features/auth/useAuth";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import * as api from "../../lib/api-client";
import { StudentDashboardPage } from "./StudentDashboardPage";

const studentAuth: AuthContextValue = {
  state: "authenticated",
  user: {
    id: "student-155",
    email: "test-student@example.edu",
    fullName: "Test Student",
    campus: "Abbasia Campus",
    roles: ["student"],
  },
  login: async () => {},
  registerStudent: async () => ({ emailVerificationRequired: false }),
  logout: async () => {},
  reloadUser: async () => {},
};

describe("StudentDashboardPage", () => {
  it("lists sections enrolled by the current student", async () => {
    const request = vi.spyOn(api, "apiRequest").mockResolvedValueOnce([
      { id: "section-1", code: "A", course_id: "course-1", course_code: "CS101", course_title: "Software Design", course_credits: 3 }
    ]);
    render(
      <QueryClientProvider client={new QueryClient()}>
        <AuthContext.Provider value={studentAuth}>
          <MemoryRouter><StudentDashboardPage /></MemoryRouter>
        </AuthContext.Provider>
      </QueryClientProvider>
    );
    expect(screen.getByRole("heading", { name: "Welcome, Test Student" })).toBeVisible();
    expect(screen.getByText("Abbasia Campus")).toBeVisible();
    expect(screen.getByRole("button", { name: "Upload Profile Photo" })).toBeVisible();
    expect(await screen.findByRole("link", { name: /Software Design/ })).toHaveAttribute("href", "/app/student/courses/section-1");
    expect(request).toHaveBeenCalledWith("/api/v1/academic/students/me/sections", expect.any(Object));
    request.mockRestore();
  });
});
