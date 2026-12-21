import { render, screen } from "@testing-library/react";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import { describe, expect, it } from "vitest";
import { AuthContext, type AuthContextValue } from "../../features/auth/useAuth";
import { StudentCourseDetailPage } from "./StudentCourseDetailPage";

const student: AuthContextValue = {
  state: "authenticated",
  user: { id: "student-1", fullName: "Test Student", roles: ["student"] },
  login: async () => {},
  registerStudent: async () => ({ emailVerificationRequired: false }),
  logout: async () => {},
  reloadUser: async () => {}
};

function renderSection(section: string) {
  const query = new QueryClient({ defaultOptions: { queries: { staleTime: Infinity } } });
  query.setQueryData(["student", "enrolled-sections"], [
    { id: "section-1", code: "A", course_id: "course-1", course_code: "CS101", course_title: "Software Design", course_credits: 3 }
  ]);
  render(
    <QueryClientProvider client={query}>
      <AuthContext.Provider value={student}>
        <MemoryRouter initialEntries={["/app/student/courses/" + section]}>
          <Routes><Route path="/app/student/courses/:courseId" element={<StudentCourseDetailPage />} /></Routes>
        </MemoryRouter>
      </AuthContext.Provider>
    </QueryClientProvider>
  );
}

describe("StudentCourseDetailPage", () => {
  it("shows the enrolled section and links to server-backed student tools", () => {
    renderSection("section-1");
    expect(screen.getByRole("heading", { name: "Software Design" })).toBeVisible();
    expect(screen.getByRole("link", { name: "Learning resources" })).toHaveAttribute("href", "/app/student/learning");
  });

  it("keeps an unregistered section unavailable", () => {
    renderSection("another-section");
    expect(screen.getByText("This course is unavailable in your registered courses.")).toBeVisible();
    expect(screen.queryByRole("heading", { name: "Software Design" })).toBeNull();
  });
});
