import { ChevronRight } from "lucide-react";
import { Link } from "react-router-dom";
import { StudentPortalHeader } from "../../components/student/StudentPortalHeader";
import { InlineError } from "../../components/ui/InlineError";
import { SectionLoader } from "../../components/ui/SectionLoader";
import { useEnrolledSections } from "../../features/student/hooks";

export function StudentDashboardPage() {
  const sections = useEnrolledSections();
  return (
    <div className="mx-auto w-full max-w-5xl space-y-6 pb-8 sm:px-4 sm:pt-4">
      <StudentPortalHeader />
      <section aria-labelledby="registered-courses-heading" className="space-y-4 px-4 sm:px-0">
        <h2 id="registered-courses-heading" className="text-lg font-bold">Registered courses</h2>
        {sections.isLoading && <SectionLoader label="Loading registered courses…" />}
        {sections.isError && <InlineError message="Could not load registered courses." onRetry={() => void sections.refetch()} />}
        {sections.data?.length === 0 && <p className="panel p-5 text-muted">Courses will appear here after you are enrolled.</p>}
        <div className="grid gap-4 md:grid-cols-2">
          {sections.data?.map((section) => (
            <Link key={section.id} to={"/app/student/courses/" + section.id}
              className="panel flex items-center justify-between gap-3 border-t-4 border-t-primary p-5 hover:border-primary">
              <div>
                <span className="text-xs font-semibold text-primary-ink">{section.course_code}</span>
                <h3 className="text-lg font-bold">{section.course_title}</h3>
                <p className="text-sm text-muted">Section {section.code} · {section.course_credits} credits</p>
              </div>
              <ChevronRight aria-hidden="true" size={18} />
            </Link>
          ))}
        </div>
      </section>
    </div>
  );
}
