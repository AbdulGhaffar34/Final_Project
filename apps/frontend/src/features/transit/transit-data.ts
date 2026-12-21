import { campuses, type CampusName } from "../campuses/catalog";

export type CapacityStatus = "SEATS_AVAILABLE" | "STANDING_ONLY" | "FULL";

export interface TransitStop {
  id: string;
  name: string;
  landmark: string;
  scheduledTime: string;
  estimatedArrival: string;
  delayMinutes: number; // 0 for on-time, positive for delayed, negative for early
  status: "PASSED" | "APPROACHING" | "SCHEDULED";
  lat?: number;
  lng?: number;
}

export interface TransitVehicle {
  busNumber: string;
  model: string;
  licensePlate: string;
  driverName: string;
  driverPhone: string;
  totalSeats: number;
  occupiedSeats: number;
  capacityStatus: CapacityStatus;
  hasAC: boolean;
  hasWifi: boolean;
  speedKmh: number;
  lastPingSecondsAgo: number;
}

export type RouteCategory = "CITY_ROUTE" | "CAMPUS_SHUTTLE";
export type RouteDirection = "INBOUND_MORNING" | "OUTBOUND_EVENING" | "CIRCULAR_LOOP";

export interface TransitRoute {
  id: string;
  category: RouteCategory;
  direction: RouteDirection;
  name: string;
  subtitle: string;
  bus: TransitVehicle;
  stops: TransitStop[];
  departureTime: string;
  expectedArrivalTime: string;
  currentLocationDesc: string;
  overallStatus: "ON_TIME" | "MINOR_DELAY" | "DISRUPTED";
  delaySummary: string;
  operatingDays: string;
}

export interface DisruptionAlert {
  id: string;
  severity: "CRITICAL" | "WARNING" | "INFO";
  category: "ROUTE_DEVIATION" | "MAINTENANCE" | "WEATHER_DELAY";
  title: string;
  affectedRoutes: string[];
  message: string;
  timestamp: string;
  actionRecommendation: string;
}

export interface SimpleBusStop {
  id: string;
  name: string;
  time: string;
}

export interface PlannedCityBus {
  id: string;
  busName: string;
  campus: CampusName;
  routeTitle: string;
  stops: SimpleBusStop[];
}

export type ShuttleScheduleKey = "regular" | "exams" | "ramzan" | "sports";
export type ShuttleDirectionKey = "from_university" | "to_university";

export interface ShuttleScheduleRouteSet {
  key: ShuttleScheduleKey;
  label: string;
  subtitle: string;
  directions: Record<ShuttleDirectionKey, PlannedCityBus[]>;
}

// Fictional times and stops for evaluating the route interface.
export const PLANNED_CITY_BUSES: PlannedCityBus[] = campuses.map(({ code, name }, index) => ({
  id: code.toLowerCase(),
  busName: "Demo Bus " + (index + 1),
  campus: name,
  routeTitle: "Sample commuter route",
  stops: [
    { id: code + "-pickup", name: "Demo pickup point", time: "08:00 AM" },
    { id: code + "-arrival", name, time: "08:30 AM" }
  ]
}));

export const TRANSIT_ALERTS: DisruptionAlert[] = [];
export const TRANSIT_ROUTES: TransitRoute[] = [];

const schedules: Array<{ key: ShuttleScheduleKey; label: string }> = [
  { key: "regular", label: "Regular timetable" },
  { key: "exams", label: "Examination timetable" },
  { key: "ramzan", label: "Ramadan timetable" },
  { key: "sports", label: "Sports timetable" }
];

export const SHUTTLE_SCHEDULE_SETS: ShuttleScheduleRouteSet[] = schedules.map(({ key, label }) => ({
  key,
  label,
  subtitle: "Example schedule",
  directions: {
    to_university: PLANNED_CITY_BUSES,
    from_university: PLANNED_CITY_BUSES.map((bus) => ({
      ...bus,
      routeTitle: "Sample return route",
      stops: [
        { id: bus.id + "-leave", name: bus.campus, time: "04:00 PM" },
        { id: bus.id + "-return", name: "Demo drop-off point", time: "04:30 PM" }
      ]
    }))
  }
}));
