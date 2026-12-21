import { Link } from "react-router-dom";
import { PageHeader } from "../../components/ui/PageHeader";
import { InlineError } from "../../components/ui/InlineError";
import { SectionLoader } from "../../components/ui/SectionLoader";
import { useAuth } from "../../features/auth/useAuth";
import { useTeacherSections } from "../../features/teacher/hooks";

export function TeacherDashboardPage() {
  const { user } = useAuth();
  const sections = useTeacherSections();
  return (
    <div className="page-container space-y-5">
      <PageHeader title={user?.fullName ? "Welcome, " + user.fullName : "Faculty workspace"} description={user?.campus ?? "Faculty workspace"} />
      <section className="panel space-y-4 p-5" aria-labelledby="assigned-classes-heading">
        <h2 id="assigned-classes-heading" className="text-lg font-bold">Assigned classes</h2>
        {sections.isLoading && <SectionLoader label="Loading assigned classes…" />}
        {sections.isError && <InlineError message="Could not load assigned classes." onRetry={() => void sections.refetch()} />}
        {sections.data?.length === 0 && <p className="text-muted">Classes will appear when they are assigned to your account.</p>}
        <ul className="divide-y divide-line">
          {sections.data?.map((section) => (
            <li key={section.id} className="py-3">
              <Link className="font-semibold text-primary-ink hover:underline" to={"/app/teacher/attendance?section=" + encodeURIComponent(section.id)}>
                {section.courseTitle ?? section.name}
              </Link>
              {section.courseTitle && <p className="text-sm text-muted">{section.courseCode} · {section.name}</p>}
            </li>
          ))}
        </ul>
      </section>
      <nav aria-label="Faculty tools" className="grid gap-3 sm:grid-cols-3">
        <Link className="panel p-4 font-semibold text-primary-ink" to="/app/teacher/timetable">Timetable</Link>
        <Link className="panel p-4 font-semibold text-primary-ink" to="/app/teacher/learning">Learning resources</Link>
        <Link className="panel p-4 font-semibold text-primary-ink" to="/app/teacher/assessments">Assessments</Link>
      </nav>
    </div>
  );
}
