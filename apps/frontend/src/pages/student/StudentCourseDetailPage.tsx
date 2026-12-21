import { Link, useParams } from "react-router-dom";
import { StudentPortalHeader } from "../../components/student/StudentPortalHeader";
import { InlineError } from "../../components/ui/InlineError";
import { SectionLoader } from "../../components/ui/SectionLoader";
import { useEnrolledSections } from "../../features/student/hooks";

export function StudentCourseDetailPage() {
  const { courseId } = useParams();
  const sections = useEnrolledSections();
  const section = sections.data?.find((item) => item.id === courseId);
  return (
    <div className="mx-auto max-w-5xl space-y-5 pb-8 sm:px-4 sm:pt-4">
      <StudentPortalHeader backTo="/app/student" backLabel="Back to registered courses" />
      <section className="panel mx-4 space-y-3 p-5 sm:mx-0">
        {sections.isLoading && <SectionLoader label="Loading course…" />}
        {sections.isError && <InlineError message="Could not load the course." onRetry={() => void sections.refetch()} />}
        {sections.isSuccess && !section && <p>This course is unavailable in your registered courses.</p>}
        {section && (
          <>
            <h2 className="text-xl font-bold">{section.course_title}</h2>
            <p className="text-muted">{section.course_code} · Section {section.code} · {section.course_credits} credits</p>
            <nav aria-label="Course tools" className="flex flex-wrap gap-4 font-semibold text-primary-ink">
              <Link to="/app/student/attendance">Attendance</Link>
              <Link to="/app/student/timetable">Timetable</Link>
              <Link to="/app/student/learning">Learning resources</Link>
              <Link to="/app/student/assessments">Assessments</Link>
            </nav>
          </>
        )}
      </section>
    </div>
  );
}
