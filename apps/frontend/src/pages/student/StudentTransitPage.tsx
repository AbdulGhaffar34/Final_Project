import { PageHeader } from "../../components/ui/PageHeader";
import { SmartTransitFleetTelemetry } from "../../components/transit/SmartTransitFleetTelemetry";

export function StudentTransitPage() {
  return (
    <div className="page-container space-y-6">
      <PageHeader
        eyebrow="Campus Logistics & Fleet Operations"
        title="Smart Transit & Fleet Telemetry"
        description="Explore example commuter and shuttle schedules for the five IUB campuses. Times and stops are demonstration data."
      />

      <SmartTransitFleetTelemetry initialCategory="CITY_ROUTE" />
    </div>
  );
}
