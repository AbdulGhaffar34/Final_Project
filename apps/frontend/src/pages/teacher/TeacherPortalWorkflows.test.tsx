import type { ReactNode } from "react";
import { render, screen } from "@testing-library/react";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { AuthContext, type AuthContextValue } from "../../features/auth/useAuth";
import { ToastProvider } from "../../components/ui/ToastProvider";
import { TeacherDashboardPage } from "./TeacherDashboardPage";
import { TeacherClassesAttendancePage } from "./TeacherClassesAttendancePage";
import { TeacherLearningPage } from "./TeacherLearningPage";
import { TeacherAssessmentsPage } from "./TeacherAssessmentsPage";
import * as teacherApi from "../../features/teacher/teacher-api";

const teacherAuth: AuthContextValue = {
  state: "authenticated",
  user: {
    id: "teacher-1",
    email: "test-teacher@example.edu",
    fullName: "Test Faculty",
    campus: "Abbasia Campus",
    roles: ["teacher"]
  },
  login: async () => {},
  registerStudent: async () => ({ emailVerificationRequired: false }),
  logout: async () => {},
  reloadUser: async () => {}
};

function renderWithProviders(ui: ReactNode, initialPath = "/app/teacher") {
  const qc = new QueryClient({
    defaultOptions: { queries: { retry: false } }
  });
  return render(
    <QueryClientProvider client={qc}>
      <AuthContext.Provider value={teacherAuth}>
        <ToastProvider>
          <MemoryRouter initialEntries={[initialPath]}>
            <Routes>
              <Route path="*" element={ui} />
            </Routes>
          </MemoryRouter>
        </ToastProvider>
      </AuthContext.Provider>
    </QueryClientProvider>
  );
}

describe("Teacher Portal Workflows", () => {
  beforeEach(() => {
    window.localStorage.clear();
    vi.spyOn(teacherApi, "getTeacherSections").mockResolvedValue([]);
    vi.spyOn(teacherApi, "getTeacherTimetable").mockResolvedValue([]);
    vi.spyOn(teacherApi, "getTeacherAssignments").mockResolvedValue([]);
    vi.spyOn(teacherApi, "getTeacherResources").mockResolvedValue([]);
    vi.spyOn(teacherApi, "getTeacherBanks").mockResolvedValue([]);
    vi.spyOn(teacherApi, "getTeacherQuestions").mockResolvedValue([]);
    vi.spyOn(teacherApi, "getTeacherQuizzes").mockResolvedValue([]);

  });

  afterEach(() => vi.restoreAllMocks());

  it("lists real assigned sections in the faculty dashboard", async () => {
    vi.mocked(teacherApi.getTeacherSections).mockResolvedValue([
      { id: "section-1", name: "Section A", courseCode: "CS101", courseTitle: "Software Design" }
    ]);
    renderWithProviders(<TeacherDashboardPage />);
    expect(screen.getByText("Abbasia Campus")).toBeVisible();
    expect(await screen.findByRole("link", { name: "Software Design" })).toHaveAttribute("href", "/app/teacher/attendance?section=section-1");
  });

  it("never offers a demo roster when there are no assigned sections", async () => {
    renderWithProviders(<TeacherClassesAttendancePage />);
    expect(await screen.findByText("No classes are assigned to your account.")).toBeVisible();
  });

  it("only offers assigned sections when creating learning resources", async () => {
    vi.mocked(teacherApi.getTeacherSections).mockResolvedValue([{ id: "section-1", name: "Section A" }]);
    renderWithProviders(<TeacherLearningPage />);
    expect(await screen.findByRole("option", { name: "Section A" })).toHaveValue("section-1");
    expect(screen.getByRole("combobox", { name: "Select Class" })).toHaveTextContent(/^Select classSection A$/);
  });

  it("uses persisted assessment workflows", async () => {
    renderWithProviders(<TeacherAssessmentsPage />);
    expect(await screen.findByRole("heading", { name: /question bank/i })).toBeVisible();
    expect(screen.getByRole("heading", { name: /submitted attempts/i })).toBeVisible();
  });
});
