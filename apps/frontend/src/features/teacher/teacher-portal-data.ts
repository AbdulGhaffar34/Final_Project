export interface FacultyClassRosterStudent {
  studentId: string;
  rollNo: string;
  name: string;
  email: string;
}

export interface FacultyClassInfo {
  id: string;
  courseCode: string;
  courseTitle: string;
  section: string;
  room: string;
  scheduleSummary: string;
  students: FacultyClassRosterStudent[];
}

export interface ClassAttendanceSlotOption {
  slot: string;
  timeRange: string;
}

export const FACULTY_TIME_SLOTS: ClassAttendanceSlotOption[] = [
  { slot: "Slot 1", timeRange: "08:30 AM – 10:00 AM" },
  { slot: "Slot 2", timeRange: "10:15 AM – 11:45 AM" },
  { slot: "Slot 3", timeRange: "12:00 PM – 01:30 PM" },
  { slot: "Slot 4", timeRange: "02:00 PM – 03:30 PM" },
  { slot: "Slot 5", timeRange: "03:45 PM – 05:15 PM" }
];

const BCS_7C_STUDENTS: FacultyClassRosterStudent[] = [
  { studentId: "stu-7c-101", rollNo: "IUB-DEMO-101", name: "Demo Student 101", email: "demo-student-101@example.edu.pk" },
  { studentId: "stu-7c-112", rollNo: "IUB-DEMO-102", name: "Demo Student 102", email: "demo-student-102@example.edu.pk" },
  { studentId: "stu-7c-118", rollNo: "IUB-DEMO-103", name: "Demo Student 103", email: "demo-student-103@example.edu.pk" },
  { studentId: "stu-7c-124", rollNo: "IUB-DEMO-104", name: "Demo Student 104", email: "demo-student-104@example.edu.pk" },
  { studentId: "stu-7c-131", rollNo: "IUB-DEMO-105", name: "Demo Student 105", email: "demo-student-105@example.edu.pk" },
  { studentId: "stu-7c-139", rollNo: "IUB-DEMO-106", name: "Demo Student 106", email: "demo-student-106@example.edu.pk" },
  { studentId: "stu-7c-145", rollNo: "IUB-DEMO-107", name: "Demo Student 107", email: "demo-student-107@example.edu.pk" },
  { studentId: "stu-7c-155", rollNo: "IUB-DEMO-108", name: "Demo Student 108", email: "demo-student-108@example.edu.pk" },
  { studentId: "stu-7c-162", rollNo: "IUB-DEMO-109", name: "Demo Student 109", email: "demo-student-109@example.edu.pk" },
  { studentId: "stu-7c-170", rollNo: "IUB-DEMO-110", name: "Demo Student 110", email: "demo-student-110@example.edu.pk" }
];

const BCS_7A_STUDENTS: FacultyClassRosterStudent[] = [
  { studentId: "stu-7a-004", rollNo: "IUB-DEMO-111", name: "Demo Student 111", email: "demo-student-111@example.edu.pk" },
  { studentId: "stu-7a-011", rollNo: "IUB-DEMO-112", name: "Demo Student 112", email: "demo-student-112@example.edu.pk" },
  { studentId: "stu-7a-019", rollNo: "IUB-DEMO-113", name: "Demo Student 113", email: "demo-student-113@example.edu.pk" },
  { studentId: "stu-7a-027", rollNo: "IUB-DEMO-114", name: "Demo Student 114", email: "demo-student-114@example.edu.pk" },
  { studentId: "stu-7a-034", rollNo: "IUB-DEMO-115", name: "Demo Student 115", email: "demo-student-115@example.edu.pk" },
  { studentId: "stu-7a-042", rollNo: "IUB-DEMO-116", name: "Demo Student 116", email: "demo-student-116@example.edu.pk" },
  { studentId: "stu-7a-049", rollNo: "IUB-DEMO-117", name: "Demo Student 117", email: "demo-student-117@example.edu.pk" },
  { studentId: "stu-7a-056", rollNo: "IUB-DEMO-118", name: "Demo Student 118", email: "demo-student-118@example.edu.pk" }
];

const BCS_8B_STUDENTS: FacultyClassRosterStudent[] = [
  { studentId: "stu-8b-203", rollNo: "IUB-DEMO-119", name: "Demo Student 119", email: "demo-student-119@example.edu.pk" },
  { studentId: "stu-8b-210", rollNo: "IUB-DEMO-120", name: "Demo Student 120", email: "demo-student-120@example.edu.pk" },
  { studentId: "stu-8b-216", rollNo: "IUB-DEMO-121", name: "Demo Student 121", email: "demo-student-121@example.edu.pk" },
  { studentId: "stu-8b-225", rollNo: "IUB-DEMO-122", name: "Demo Student 122", email: "demo-student-122@example.edu.pk" },
  { studentId: "stu-8b-233", rollNo: "IUB-DEMO-123", name: "Demo Student 123", email: "demo-student-123@example.edu.pk" },
  { studentId: "stu-8b-241", rollNo: "IUB-DEMO-124", name: "Demo Student 124", email: "demo-student-124@example.edu.pk" },
  { studentId: "stu-8b-248", rollNo: "IUB-DEMO-125", name: "Demo Student 125", email: "demo-student-125@example.edu.pk" },
  { studentId: "stu-8b-259", rollNo: "IUB-DEMO-126", name: "Demo Student 126", email: "demo-student-126@example.edu.pk" }
];

export const FACULTY_CLASSES: FacultyClassInfo[] = [
  {
    id: "cls-compiler-7c",
    courseCode: "CSC-354",
    courseTitle: "Compiler Construction",
    section: "BCS-7C",
    room: "Room C-204 (C Block, 2nd Floor)",
    scheduleSummary: "Mon / Wed · Slot 2 (10:15 AM – 11:45 AM)",
    students: BCS_7C_STUDENTS
  },
  {
    id: "cls-compiler-7a",
    courseCode: "CSC-354",
    courseTitle: "Compiler Construction Lab",
    section: "BCS-7A",
    room: "Software Lab 2 (C Block, Ground Floor)",
    scheduleSummary: "Tue / Thu · Slot 4 (02:00 PM – 03:30 PM)",
    students: BCS_7A_STUDENTS
  },
  {
    id: "cls-ai-8b",
    courseCode: "CSC-462",
    courseTitle: "Artificial Intelligence",
    section: "BCS-8B",
    room: "Room A-201 (A Block, 2nd Floor)",
    scheduleSummary: "Wed / Fri · Slot 5 (03:45 PM – 05:15 PM)",
    students: BCS_8B_STUDENTS
  }
];

export type BinaryAttendanceStatus = "PRESENT" | "ABSENT";

export interface SavedAttendanceSheet {
  key: string; // `${classId}__${date}__${slot}`
  classId: string;
  date: string;
  slot: string;
  submittedAt: string;
  records: Record<string, BinaryAttendanceStatus>;
}

export interface FolderAssessmentMarkRow {
  studentId: string;
  rollNo: string;
  studentName: string;
  submittedFile: string;
  marks: number | null;
}

export interface ClassAssessmentFolder {
  id: string;
  classId: string;
  folderName: "Assignment 1" | "Assignment 2" | "Quizzes";
  subtitle: string;
  maxMarks: number;
  rows: FolderAssessmentMarkRow[];
}

export const ATTENDANCE_SHEETS_STORAGE_KEY = "smart_edu_teacher_attendance_sheets_v1";
export const FOLDER_GRADES_STORAGE_KEY = "smart_edu_teacher_folder_grades_v1";
export const LOCAL_RESOURCES_STORAGE_KEY = "smart_edu_teacher_local_resources_v1";

function buildFolderRows(
  students: FacultyClassRosterStudent[],
  folderName: ClassAssessmentFolder["folderName"],
  maxMarks: number,
  leaveSomeUngraded: boolean
): FolderAssessmentMarkRow[] {
  return students.map((stu, index) => {
    const filePrefix =
      folderName === "Quizzes"
        ? "quiz_attempt"
        : folderName.toLowerCase().replace(/\s+/g, "_");
    const ext = folderName === "Quizzes" ? "sheet" : "pdf";
    const isPending = leaveSomeUngraded && index >= students.length - 4;
    const sampleScore = Math.max(
      Math.round(maxMarks * 0.55 * 2) / 2,
      Math.min(maxMarks, maxMarks - ((index % 4) * 0.5))
    );
    return {
      studentId: stu.studentId,
      rollNo: stu.rollNo,
      studentName: stu.name,
      submittedFile: `${stu.rollNo}_${filePrefix}.${ext}`,
      marks: isPending ? null : sampleScore
    };
  });
}

export function createInitialAssessmentFolders(): ClassAssessmentFolder[] {
  const folders: ClassAssessmentFolder[] = [];
  for (const cls of FACULTY_CLASSES) {
    folders.push(
      {
        id: `${cls.id}-as-1`,
        classId: cls.id,
        folderName: "Assignment 1",
        subtitle:
          cls.courseCode === "CSC-462"
            ? "Midterm Lab Project"
            : "Assignment 1 (Flex Lexical Analyzer)",
        maxMarks: 10,
        rows: buildFolderRows(
          cls.students,
          "Assignment 1",
          10,
          cls.id === "cls-compiler-7c"
        )
      },
      {
        id: `${cls.id}-as-2`,
        classId: cls.id,
        folderName: "Assignment 2",
        subtitle:
          cls.courseCode === "CSC-462"
            ? "Heuristic Search Report"
            : "Assignment 2 (LL(1) & Syntax Parser)",
        maxMarks: 10,
        rows: buildFolderRows(cls.students, "Assignment 2", 10, false)
      },
      {
        id: `${cls.id}-quizzes`,
        classId: cls.id,
        folderName: "Quizzes",
        subtitle: `${cls.courseTitle} — Quizzes Gradebook`,
        maxMarks: 10,
        rows: buildFolderRows(cls.students, "Quizzes", 10, false)
      }
    );
  }
  return folders;
}

export function loadSavedAttendanceSheets(): Record<string, SavedAttendanceSheet> {
  try {
    const raw = localStorage.getItem(ATTENDANCE_SHEETS_STORAGE_KEY);
    if (raw) return JSON.parse(raw) as Record<string, SavedAttendanceSheet>;
  } catch {
    // ignore corrupted local cache
  }
  const initialRecords: Record<string, BinaryAttendanceStatus> = {};
  BCS_8B_STUDENTS.forEach((s, idx) => {
    initialRecords[s.studentId] = idx === 2 ? "ABSENT" : "PRESENT";
  });
  const today = new Date().toISOString().slice(0, 10);
  const seedKey = `cls-ai-8b__${today}__Slot 5`;
  return {
    [seedKey]: {
      key: seedKey,
      classId: "cls-ai-8b",
      date: today,
      slot: "Slot 5",
      submittedAt: "Today, 03:50 PM",
      records: initialRecords
    }
  };
}

export function saveAttendanceSheet(sheet: SavedAttendanceSheet) {
  const existing = loadSavedAttendanceSheets();
  const next = { ...existing, [sheet.key]: sheet };
  try {
    localStorage.setItem(ATTENDANCE_SHEETS_STORAGE_KEY, JSON.stringify(next));
  } catch {
    // ignore storage quota errors
  }
  return next;
}

export function loadFolderGrades(): ClassAssessmentFolder[] {
  try {
    const raw = localStorage.getItem(FOLDER_GRADES_STORAGE_KEY);
    if (raw) return JSON.parse(raw) as ClassAssessmentFolder[];
  } catch {
    // ignore
  }
  return createInitialAssessmentFolders();
}

export function saveFolderGrades(folders: ClassAssessmentFolder[]) {
  try {
    localStorage.setItem(FOLDER_GRADES_STORAGE_KEY, JSON.stringify(folders));
  } catch {
    // ignore
  }
}

export interface LocalTeacherResource {
  id: string;
  title: string;
  description: string;
  resourceType: string;
  sectionLabel: string;
  fileName?: string;
  createdAt: string;
}

export function loadLocalTeacherResources(): LocalTeacherResource[] {
  try {
    const raw = localStorage.getItem(LOCAL_RESOURCES_STORAGE_KEY);
    if (raw) return JSON.parse(raw) as LocalTeacherResource[];
  } catch {
    // ignore
  }
  return [
    {
      id: "loc-res-1",
      title: "Week 06 — Lexical Analysis & DFA Slides (PDF)",
      description: "Complete lecture deck for SP23-BCS-7C Compiler Construction.",
      resourceType: "FILE",
      sectionLabel: "CSC-354 · BCS-7C",
      fileName: "week06-lexical-dfa.pdf",
      createdAt: "Today"
    }
  ];
}

export function saveLocalTeacherResources(items: LocalTeacherResource[]) {
  try {
    localStorage.setItem(LOCAL_RESOURCES_STORAGE_KEY, JSON.stringify(items));
  } catch {
    // ignore
  }
}
