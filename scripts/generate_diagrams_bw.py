"""High-Resolution Black & White (Monochrome) Academic Diagram Generator for SmartEdu.

Strictly adheres to:
1. 100% Monochrome / Black and White (No colors: pure white background, solid black borders, black text, light gray shading if needed).
2. High Legibility & Readability: Generous font sizes (9pt - 14pt bold), clear padding, uncluttered layout.
3. 300 DPI publication resolution for crystal-clear printing and on-screen viewing in Word.
4. COMSATS FYP & IEEE academic styling.
"""

from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon

DIAGRAMS_DIR = Path(r"c:\black_paper\Projects\smart-education-platform\scripts\diagrams")
DIAGRAMS_DIR.mkdir(parents=True, exist_ok=True)

# Strict Monochrome Palette
COLOR_BG = "#ffffff"       # Pure white
COLOR_FG = "#000000"       # Pure black
COLOR_BORDER = "#000000"   # Pure black border
COLOR_FILL_LIGHT = "#f8f8f8" # 3% gray fill
COLOR_FILL_BOX = "#f0f0f0"   # 6% gray fill
COLOR_FILL_HEADER = "#e4e4e4"# 11% gray header
COLOR_MUTED_TEXT = "#333333" # Dark charcoal for secondary text

plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['text.color'] = COLOR_FG
plt.rcParams['axes.edgecolor'] = COLOR_BORDER

def save_bw_diagram(fig, filename):
    out_path = DIAGRAMS_DIR / filename
    fig.tight_layout()
    fig.savefig(out_path, dpi=300, facecolor=COLOR_BG, edgecolor='none', bbox_inches='tight', pad_inches=0.15)
    plt.close(fig)
    print(f"Generated B&W diagram: {out_path} ({out_path.stat().st_size} bytes)")
    return out_path

# ==============================================================================
# 1. FIGURE 3.1: USE CASE DIAGRAM (BLACK & WHITE)
# ==============================================================================
def generate_use_case_bw():
    fig, ax = plt.subplots(figsize=(11.0, 10.0))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor(COLOR_BG)
    ax.set_facecolor(COLOR_BG)

    # Title
    ax.text(50, 97.5, "Figure 3.1: Use Case Diagram for SmartEdu Platform",
            ha='center', va='center', fontsize=13, fontweight='bold', color=COLOR_FG)

    # System boundary box
    sys_box = FancyBboxPatch((23, 4), 54, 90, boxstyle="round,pad=1.0,rounding_size=1.5",
                             facecolor=COLOR_BG, edgecolor=COLOR_BORDER, linewidth=2.0, linestyle="--")
    ax.add_patch(sys_box)
    ax.text(50, 91.5, "System Boundary: SmartEdu Platform", ha='center', va='center',
            fontsize=11.5, fontweight='bold', color=COLOR_FG)

    # Actor drawing helper
    def draw_actor(x, y, label, role_tag=""):
        # Head
        head = Circle((x, y + 3.4), 1.8, facecolor=COLOR_BG, edgecolor=COLOR_BORDER, linewidth=2.0)
        ax.add_patch(head)
        # Body
        ax.plot([x, x], [y + 1.6, y - 2.0], color=COLOR_BORDER, lw=2.2)
        # Arms
        ax.plot([x - 2.5, x + 2.5], [y + 0.4, y + 0.4], color=COLOR_BORDER, lw=2.2)
        # Legs
        ax.plot([x, x - 2.2], [y - 2.0, y - 5.0], color=COLOR_BORDER, lw=2.2)
        ax.plot([x, x + 2.2], [y - 2.0, y - 5.0], color=COLOR_BORDER, lw=2.2)
        # Text
        ax.text(x, y - 7.0, label, ha='center', va='top', fontsize=9.5, fontweight='bold', color=COLOR_FG)
        if role_tag:
            ax.text(x, y - 9.2, role_tag, ha='center', va='top', fontsize=8.0, fontstyle='italic', color=COLOR_MUTED_TEXT)

    # Draw Actors
    draw_actor(10, 77, "Student", "(Primary Learner)")
    draw_actor(10, 34, "Faculty", "(Lecturer / Supervisor)")
    draw_actor(90, 77, "Campus Admin", "(Registrar / Operations)")
    draw_actor(90, 48, "Autonomous AI", "(Gemini / LangGraph)")
    draw_actor(90, 20, "Visitor / Guest", "(Public User)")

    # 10 Use Cases inside boundary
    use_cases = [
        (1, 50, 85.5, "UC-01: Universal SSO & Role-Based Authentication", 38, 4.4),
        (2, 50, 78.0, "UC-02: Navigate Student Academic Cockpit & Courses", 37, 4.2),
        (3, 50, 70.5, "UC-03: Ingest Syllabi & Lecture Vault (.pdf / .docx)", 38, 4.2),
        (4, 50, 62.5, "UC-04: Generate Grounded AI Practice Assessment", 38, 4.2),
        (5, 50, 54.5, "UC-05: Evaluate Assessment & Render KaTeX Proofs", 39, 4.4),
        (6, 50, 46.5, "UC-06: Mark Digital Attendance & 75% Guard Alert", 38, 4.2),
        (7, 50, 38.5, "UC-07: Query Dynamic Space Finder & Free Rooms", 38, 4.2),
        (8, 50, 30.5, "UC-08: View Real-Time Commuter Transit Telemetry", 38, 4.2),
        (9, 50, 22.5, "UC-09: Explore Campus Wayfinding & Directory", 37, 4.2),
        (10, 50, 14.5, "UC-10: Browse Marquee Events & Sports Brackets", 37, 4.2),
        (11, 50, 7.0, "UC-11: Resolve Room Conflicts & Manage Facilities", 38, 4.2),
    ]

    for u_id, x, y, title, w, h in use_cases:
        oval = patches.Ellipse((x, y), w, h, facecolor=COLOR_FILL_LIGHT, edgecolor=COLOR_BORDER, linewidth=1.6)
        ax.add_patch(oval)
        ax.text(x, y, title, ha='center', va='center', fontsize=8.8, fontweight='bold', color=COLOR_FG)

    # Association lines
    def draw_line(x1, y1, x2, y2, ls='-'):
        ax.plot([x1, x2], [y1, y2], color=COLOR_BORDER, linestyle=ls, linewidth=1.3, zorder=1)

    # Student connections
    draw_line(12, 77, 31, 85.5)
    draw_line(12, 77, 31.5, 78.0)
    draw_line(12, 75, 31, 70.5)
    draw_line(12, 73, 31, 62.5)
    draw_line(12, 71, 30.5, 54.5)
    draw_line(12, 69, 31, 38.5)
    draw_line(12, 67, 31, 30.5)
    draw_line(12, 65, 31.5, 22.5)

    # Faculty connections
    draw_line(12, 36, 31, 85.5)
    draw_line(12, 35, 31, 70.5)
    draw_line(12, 34, 31, 46.5)
    draw_line(12, 32, 31, 38.5)
    draw_line(12, 30, 31.5, 22.5)

    # Admin connections
    draw_line(88, 77, 69, 85.5)
    draw_line(88, 75, 69, 46.5)
    draw_line(88, 73, 68.5, 14.5)
    draw_line(88, 71, 69, 7.0)

    # AI Subsystem connections
    draw_line(88, 50, 69, 70.5, ls='--')
    draw_line(88, 48, 69, 62.5, ls='--')
    draw_line(88, 46, 69.5, 54.5, ls='--')

    # Visitor connections
    draw_line(88, 22, 69, 30.5)
    draw_line(88, 20, 68.5, 22.5)
    draw_line(88, 18, 68.5, 14.5)

    # Stereotype labels
    ax.annotate("<<include>> SHA-256", xy=(46, 70.5), xytext=(35, 67.0),
                arrowprops=dict(arrowstyle="->", color=COLOR_BORDER, lw=1.2, ls=":"),
                fontsize=8.0, color=COLOR_FG, fontweight='bold')
    ax.annotate("<<extend>> Mastery Radar", xy=(54, 54.5), xytext=(61, 58.5),
                arrowprops=dict(arrowstyle="->", color=COLOR_BORDER, lw=1.2, ls=":"),
                fontsize=8.0, color=COLOR_FG, fontweight='bold')

    return save_bw_diagram(fig, "diagram_fig3_1_use_case.png")

# ==============================================================================
# 2. FIGURE 4.1: SYSTEM ARCHITECTURE (BLACK & WHITE)
# ==============================================================================
def generate_architecture_bw():
    fig, ax = plt.subplots(figsize=(11.5, 11.5))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor(COLOR_BG)
    ax.set_facecolor(COLOR_BG)

    ax.text(50, 98.0, "Figure 4.1: Six-Tier Distributed System Architecture of SmartEdu",
            ha='center', va='center', fontsize=13, fontweight='bold', color=COLOR_FG)

    # 6 Layers definition: (y_bottom, height, title)
    layers = [
        (84.0, 12.0, "Tier 1: Presentation & Client Gateway Layer (SPA & Mobile PWA)"),
        (68.0, 13.5, "Tier 2: API Gateway & Security Ingress Layer (FastAPI / ASGI)"),
        (47.5, 18.0, "Tier 3: Core Academic Application Microservice Mesh"),
        (29.5, 15.5, "Tier 4: AI & Workflow Orchestration Pipeline Layer"),
        (13.5, 13.5, "Tier 5: Data Persistence & Vector Storage Layer (PostgreSQL 16 + pgvector)"),
        (2.0, 9.0, "Tier 6: Infrastructure, Telemetry & Observability Envelope")
    ]

    for y_b, h, title in layers:
        box = FancyBboxPatch((3.5, y_b), 93.0, h, boxstyle="round,pad=0.8,rounding_size=1.2",
                             facecolor=COLOR_BG, edgecolor=COLOR_BORDER, linewidth=1.8)
        ax.add_patch(box)
        # Header banner inside tier
        header_bar = FancyBboxPatch((3.5, y_b + h - 3.2), 93.0, 3.2, boxstyle="round,pad=0.2,rounding_size=0.6",
                                    facecolor=COLOR_FILL_HEADER, edgecolor=COLOR_BORDER, linewidth=1.0)
        ax.add_patch(header_bar)
        ax.text(6, y_b + h - 1.6, title, ha='left', va='center', fontsize=10.0, fontweight='bold', color=COLOR_FG)

    # Helper for sub-component boxes
    def draw_comp(x, y, w, h, title, subtitle=""):
        c_box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=0.8",
                               facecolor=COLOR_FILL_BOX, edgecolor=COLOR_BORDER, linewidth=1.2)
        ax.add_patch(c_box)
        if subtitle:
            ax.text(x + w/2, y + h/2 + 1.2, title, ha='center', va='center', fontsize=8.8, fontweight='bold', color=COLOR_FG)
            ax.text(x + w/2, y + h/2 - 1.4, subtitle, ha='center', va='center', fontsize=7.6, color=COLOR_MUTED_TEXT)
        else:
            ax.text(x + w/2, y + h/2, title, ha='center', va='center', fontsize=8.8, fontweight='bold', color=COLOR_FG)

    # Tier 1 Components
    draw_comp(6, 85.5, 21, 6.5, "React 19 SPA", "Vite + Tailwind CSS")
    draw_comp(29, 85.5, 20, 6.5, "TanStack Query v5", "Client State & Cache")
    draw_comp(51, 85.5, 20, 6.5, "KaTeX 0.16 Engine", "LaTeX Proof Rendering")
    draw_comp(73, 85.5, 21, 6.5, "Recharts Visualizer", "SVG Topic Mastery Radar")

    # Tier 2 Components
    draw_comp(6, 69.5, 17, 7.5, "Universal Gateway", "Ingress & Routing")
    draw_comp(24.5, 69.5, 17, 7.5, "RS256 JWT Auth", "Token Verification")
    draw_comp(43, 69.5, 17, 7.5, "Argon2id Hashing", "Credential Security")
    draw_comp(61.5, 69.5, 17, 7.5, "RBAC Interceptor", "Role Enforcement")
    draw_comp(80, 69.5, 14.5, 7.5, "Rate Limiter", "Sliding Window")

    # Tier 3 Components (8 Microservices)
    draw_comp(6, 56.5, 21, 5.5, "Identity Service", "SSO, Roles & Audit")
    draw_comp(29, 56.5, 20, 5.5, "Academic Service", "Courses, Enrolls, Grades")
    draw_comp(51, 56.5, 20, 5.5, "Learning Service", "Vault & Resource Parser")
    draw_comp(73, 56.5, 21, 5.5, "Assessment Service", "Quiz Gen & Diagnostics")

    draw_comp(6, 49.0, 21, 5.5, "Attendance Service", "75% Guard Telemetry")
    draw_comp(29, 49.0, 20, 5.5, "Scheduling Service", "Weekly Timetable Engine")
    draw_comp(51, 49.0, 20, 5.5, "Facility Service", "Dynamic Space Finder")
    draw_comp(73, 49.0, 21, 5.5, "Platform Service", "Transit, Events & Maps")

    # Tier 4 Components (AI Pipeline)
    draw_comp(6, 31.0, 21, 9.5, "LangGraph Graph", "Cyclic State Machine\n6-Node Assessment Flow")
    draw_comp(29, 31.0, 20, 9.5, "Gemini 2.0 Flash", "Sub-Second Reasoning\nBloom's MCQ Generation")
    draw_comp(51, 31.0, 20, 9.5, "text-embedding-004", "768-dim Dense Vectors\nCosine Similarity Search")
    draw_comp(73, 31.0, 21, 9.5, "PyMuPDF (fitz)", "Binary Text Extraction\n500/50 Token Chunking")

    # Tier 5 Components (Storage)
    draw_comp(6, 15.0, 28, 8.0, "PostgreSQL 16 Relational Core", "ACID Multi-Tenant Schemas\nUsers, Courses, Timetables, Grades")
    draw_comp(36, 15.0, 28, 8.0, "pgvector Extension Index", "HNSW Vector Indexing\nCosine Distance Document Match")
    draw_comp(66, 15.0, 28, 8.0, "Subject Document Vault", "SHA-256 Deduplicated Storage\nSyllabi, Slides & Past Papers")

    # Tier 6 Components (Infrastructure)
    draw_comp(6, 3.2, 28, 5.0, "Docker Containers", "Alpine Linux Microservice Mesh")
    draw_comp(36, 3.2, 28, 5.0, "Structured JSON Logging", "Tamper-Evident Audit Trails")
    draw_comp(66, 3.2, 28, 5.0, "Health Telemetry", "Readiness & Liveness Probes")

    # Connecting vertical arrows
    arrow_props = dict(facecolor=COLOR_BORDER, edgecolor='none', width=1.5, headwidth=5.5, headlength=7.0)
    for x_arr in [20, 50, 80]:
        ax.annotate('', xy=(x_arr, 84.0), xytext=(x_arr, 81.5), arrowprops=arrow_props)
        ax.annotate('', xy=(x_arr, 68.0), xytext=(x_arr, 65.5), arrowprops=arrow_props)
        ax.annotate('', xy=(x_arr, 47.5), xytext=(x_arr, 45.0), arrowprops=arrow_props)
        ax.annotate('', xy=(x_arr, 29.5), xytext=(x_arr, 27.0), arrowprops=arrow_props)
        ax.annotate('', xy=(x_arr, 13.5), xytext=(x_arr, 11.0), arrowprops=arrow_props)

    return save_bw_diagram(fig, "diagram_fig4_1_architecture.png")

# ==============================================================================
# 3. FIGURE 4.2: ENTITY-RELATIONSHIP & DATA ARCHITECTURE (BLACK & WHITE)
# ==============================================================================
def generate_erd_bw():
    fig, ax = plt.subplots(figsize=(12.0, 11.0))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor(COLOR_BG)
    ax.set_facecolor(COLOR_BG)

    ax.text(50, 98.2, "Figure 4.2: Entity-Relationship Model & Data Architecture of SmartEdu",
            ha='center', va='center', fontsize=13, fontweight='bold', color=COLOR_FG)

    def draw_erd_entity(x, y, w, h, name, fields):
        # Outer box
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=0.6",
                             facecolor=COLOR_BG, edgecolor=COLOR_BORDER, linewidth=1.6)
        ax.add_patch(box)
        # Header box
        hdr_h = 3.6
        hdr = FancyBboxPatch((x, y + h - hdr_h), w, hdr_h, boxstyle="round,pad=0.2,rounding_size=0.6",
                             facecolor=COLOR_FILL_HEADER, edgecolor=COLOR_BORDER, linewidth=1.2)
        ax.add_patch(hdr)
        ax.text(x + w/2, y + h - hdr_h/2, name, ha='center', va='center', fontsize=9.2, fontweight='bold', color=COLOR_FG)

        # Fields
        curr_y = y + h - hdr_h - 1.8
        for fld in fields:
            is_key = "[PK]" in fld or "[FK]" in fld
            weight = "bold" if is_key else "normal"
            ax.text(x + 1.2, curr_y, fld, ha='left', va='center', fontsize=8.2, fontweight=weight, color=COLOR_FG)
            curr_y -= 1.8

    # 11 Entities definition
    entities = [
        # (x, y, w, h, name, fields)
        (3, 75, 21, 20, "USER", [
            "+ user_id: UUID [PK]",
            "+ reg_no_emp_id: str",
            "+ email: str",
            "+ password_hash: str",
            "+ role: RoleEnum",
            "+ department_id: UUID [FK]",
            "+ created_at: datetime"
        ]),

        (28, 75, 21, 20, "COURSE", [
            "+ course_id: UUID [PK]",
            "+ course_code: str",
            "+ title: str",
            "+ credit_hours: int",
            "+ department_id: UUID [FK]",
            "+ syllabus_url: str"
        ]),

        (53, 75, 22, 20, "DOCUMENT_VAULT", [
            "+ doc_id: UUID [PK]",
            "+ course_id: UUID [FK]",
            "+ file_name: str",
            "+ file_hash_sha256: str",
            "+ storage_path: str",
            "+ uploaded_by: UUID [FK]"
        ]),

        (79, 75, 18, 20, "DOCUMENT_CHUNK", [
            "+ chunk_id: UUID [PK]",
            "+ doc_id: UUID [FK]",
            "+ chunk_index: int",
            "+ content_text: text",
            "+ embedding: vector(768)"
        ]),

        (3, 44, 21, 21, "ENROLLMENT", [
            "+ enrollment_id: UUID [PK]",
            "+ student_id: UUID [FK]",
            "+ course_id: UUID [FK]",
            "+ semester: str",
            "+ current_grade: str",
            "+ attendance_pct: float"
        ]),

        (28, 44, 21, 21, "TIMETABLE_SLOT", [
            "+ slot_id: UUID [PK]",
            "+ course_id: UUID [FK]",
            "+ instructor_id: UUID [FK]",
            "+ room_id: UUID [FK]",
            "+ day_of_week: int",
            "+ start_time: time",
            "+ end_time: time"
        ]),

        (53, 44, 22, 21, "FACILITY_ROOM", [
            "+ room_id: UUID [PK]",
            "+ block_name: str",
            "+ floor: int",
            "+ room_number: str",
            "+ capacity: int",
            "+ amenities: list[str]"
        ]),

        (79, 44, 18, 21, "ATTENDANCE_RECORD", [
            "+ record_id: UUID [PK]",
            "+ slot_id: UUID [FK]",
            "+ student_id: UUID [FK]",
            "+ date: date",
            "+ status: StatusEnum",
            "+ compliance_alert: bool"
        ]),

        (3, 11, 25, 22, "ASSESSMENT_SESSION", [
            "+ session_id: UUID [PK]",
            "+ student_id: UUID [FK]",
            "+ course_id: UUID [FK]",
            "+ target_bloom: BloomEnum",
            "+ total_questions: int",
            "+ score_obtained: float",
            "+ completed_at: datetime"
        ]),

        (34, 11, 29, 22, "ASSESSMENT_QUESTION", [
            "+ question_id: UUID [PK]",
            "+ session_id: UUID [FK]",
            "+ stem_text: text",
            "+ options_json: JSON",
            "+ correct_index: int",
            "+ latex_proof: text",
            "+ bloom_level: str"
        ]),

        (69, 11, 28, 22, "TOPIC_MASTERY", [
            "+ mastery_id: UUID [PK]",
            "+ student_id: UUID [FK]",
            "+ course_id: UUID [FK]",
            "+ topic_name: str",
            "+ proficiency_percent: float",
            "+ status: MasteryEnum",
            "+ last_evaluated_at: datetime"
        ])
    ]

    for x, y, w, h, name, flds in entities:
        draw_erd_entity(x, y, w, h, name, flds)

    # Relationship connectors with cardinalities
    def draw_rel(p1, p2, l1="1", l2="N"):
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=COLOR_BORDER, lw=1.5, zorder=2)
        ax.text(p1[0] + 1.2, p1[1] - 0.6, l1, fontsize=9.0, fontweight='bold', color=COLOR_FG)
        ax.text(p2[0] - 2.0, p2[1] - 0.6, l2, fontsize=9.0, fontweight='bold', color=COLOR_FG)

    draw_rel((13.5, 75), (13.5, 65), "1", "N") # USER -> ENROLLMENT
    draw_rel((28, 80), (24, 60), "1", "N")     # COURSE -> ENROLLMENT
    draw_rel((38.5, 75), (38.5, 65), "1", "N") # COURSE -> TIMETABLE_SLOT
    draw_rel((53, 54), (49, 54), "1", "N")     # FACILITY -> TIMETABLE_SLOT
    draw_rel((49, 47), (79, 47), "1", "N")     # TIMETABLE -> ATTENDANCE
    draw_rel((49, 85), (53, 85), "1", "N")     # COURSE -> DOC_VAULT
    draw_rel((75, 85), (79, 85), "1", "N")     # DOC_VAULT -> CHUNKS
    draw_rel((10, 44), (10, 33), "1", "N")     # USER -> ASSESSMENT_SESSION
    draw_rel((28, 22), (34, 22), "1", "N")     # SESSION -> QUESTION
    draw_rel((24, 44), (69, 28), "1", "N")     # USER -> TOPIC_MASTERY

    return save_bw_diagram(fig, "diagram_fig4_5_class_erd.png")

# ==============================================================================
# 4. FIGURE 4.3: LANGGRAPH ASSESSMENT PIPELINE (BLACK & WHITE)
# ==============================================================================
def generate_langgraph_bw():
    fig, ax = plt.subplots(figsize=(11.0, 10.0))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor(COLOR_BG)
    ax.set_facecolor(COLOR_BG)

    ax.text(50, 97.5, "Figure 4.3: LangGraph Bloom's Taxonomy Multi-Node Test Generator Pipeline",
            ha='center', va='center', fontsize=12.5, fontweight='bold', color=COLOR_FG)

    # State Box at top right
    state_box = FancyBboxPatch((64, 76), 33, 18, boxstyle="round,pad=0.6,rounding_size=1.0",
                               facecolor=COLOR_FILL_LIGHT, edgecolor=COLOR_BORDER, linewidth=1.5)
    ax.add_patch(state_box)
    ax.text(80.5, 91.5, "LangGraph AssessmentState", ha='center', va='center', fontsize=9.5, fontweight='bold', color=COLOR_FG)
    state_items = [
        "• course_id, topic: str",
        "• target_bloom_level: Enum",
        "• retrieved_context: list[str]",
        "• candidate_mcqs: list[dict]",
        "• audit_verdict: bool (score >= 0.85)",
        "• retry_counter: int (max 2)",
        "• validated_latex_payload: dict"
    ]
    for idx, item in enumerate(state_items):
        ax.text(66, 88.0 - idx * 2.0, item, ha='left', va='center', fontsize=8.0, color=COLOR_FG)

    # Start Node
    start_circle = Circle((12, 88), 4.2, facecolor=COLOR_FILL_HEADER, edgecolor=COLOR_BORDER, lw=2.0)
    ax.add_patch(start_circle)
    ax.text(12, 88, "START\nRequest", ha='center', va='center', fontsize=8.5, fontweight='bold', color=COLOR_FG)

    # Pipeline Node Drawer
    def draw_graph_node(x, y, w, h, num, title, desc, is_audit=False):
        bg = COLOR_FILL_BOX if is_audit else COLOR_BG
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.0",
                             facecolor=bg, edgecolor=COLOR_BORDER, linewidth=1.6)
        ax.add_patch(box)
        ax.text(x + w/2, y + h - 2.4, f"Node {num}: {title}", ha='center', va='center', fontsize=9.2, fontweight='bold', color=COLOR_FG)
        ax.text(x + w/2, y + h/2 - 1.2, desc, ha='center', va='center', fontsize=8.0, color=COLOR_MUTED_TEXT)

    # 6 Nodes
    draw_graph_node(22, 83.5, 38, 9.0, "1", "Input Validator & Scope Resolver", "Validates Course ID, Syllabus Topic & Bloom Level\nInitializes execution state vector")
    draw_graph_node(22, 69.5, 38, 9.0, "2", "Vector Context Retrieval (RAG)", "Embeds topic query via text-embedding-004\nQueries pgvector HNSW index (cosine similarity >= 0.75)")
    draw_graph_node(22, 55.5, 38, 9.0, "3", "Candidate Generator (Gemini 2.0)", "Sub-second reasoning via Google Gemini 2.0 Flash\nSynthesizes 4-option MCQs + step-by-step LaTeX proofs")
    draw_graph_node(22, 39.5, 38, 10.5, "4", "Distractor & Ambiguity Auditor", "Evaluates plausibility of options, eliminates duplicate\nanswers, checks for negative stems and clueing flaws", is_audit=True)
    draw_graph_node(22, 24.5, 38, 9.5, "5", "KaTeX Math Proof & Formula Verifier", "Parses LaTeX equations via regex & KaTeX syntax check\nEnsures complete step-by-step mathematical proofs")
    draw_graph_node(22, 9.5, 38, 9.5, "6", "Final Assessment Assembler", "Serializes validated questions into JSON schema\nPersists assessment session & questions to PostgreSQL")

    # End Node
    end_circle = Circle((78, 14.25), 4.5, facecolor=COLOR_FILL_HEADER, edgecolor=COLOR_BORDER, lw=2.0)
    ax.add_patch(end_circle)
    ax.text(78, 14.25, "FINALIZE\n& Emit", ha='center', va='center', fontsize=8.5, fontweight='bold', color=COLOR_FG)

    # Arrows
    arrow_props = dict(facecolor=COLOR_BORDER, edgecolor='none', width=1.5, headwidth=5.5, headlength=7.0)

    ax.annotate('', xy=(22, 88), xytext=(16.2, 88), arrowprops=arrow_props)
    ax.annotate('', xy=(41, 78.5), xytext=(41, 83.5), arrowprops=arrow_props)
    ax.annotate('', xy=(41, 64.5), xytext=(41, 69.5), arrowprops=arrow_props)
    ax.annotate('', xy=(41, 50.0), xytext=(41, 55.5), arrowprops=arrow_props)

    # Node 4 -> Node 5 (Audit Valid)
    ax.annotate('', xy=(41, 34.0), xytext=(41, 39.5), arrowprops=arrow_props)
    ax.text(42.5, 36.8, "Verdict: Valid (score >= 0.85)", fontsize=8.2, fontweight='bold', color=COLOR_FG)

    # Node 4 -> Loop back to Node 3 (Audit Failed)
    ax.plot([22, 14, 14, 22], [44.75, 44.75, 60.0, 60.0], color=COLOR_BORDER, linestyle='--', lw=1.6)
    ax.annotate('', xy=(22, 60.0), xytext=(20, 60.0), arrowprops=dict(facecolor=COLOR_BORDER, edgecolor='none', width=1.2, headwidth=4.5))
    ax.text(12, 52.5, "Audit Failed\n(Retry <= 2)", ha='center', va='center', fontsize=8.0, fontweight='bold', color=COLOR_FG)

    # Node 5 -> Node 6
    ax.annotate('', xy=(41, 19.0), xytext=(41, 24.5), arrowprops=arrow_props)

    # Node 6 -> End
    ax.annotate('', xy=(73.5, 14.25), xytext=(60, 14.25), arrowprops=arrow_props)

    return save_bw_diagram(fig, "diagram_fig4_3_langgraph_pipeline.png")

# ==============================================================================
# 5. FIGURE 4.4: SEQUENCE DIAGRAM (BLACK & WHITE)
# ==============================================================================
def generate_sequence_bw():
    fig, ax = plt.subplots(figsize=(11.5, 11.0))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor(COLOR_BG)
    ax.set_facecolor(COLOR_BG)

    ax.text(50, 98.0, "Figure 4.4: Sequence Diagram for Assessment Generation and Diagnostic Grading",
            ha='center', va='center', fontsize=12.5, fontweight='bold', color=COLOR_FG)

    participants = [
        (10, "Student\n(Browser SPA)"),
        (26, "Universal Gateway\n(FastAPI Ingress)"),
        (42, "Identity Service\n(RS256 / RBAC)"),
        (58, "Learning Service\n(LangGraph Graph)"),
        (74, "PostgreSQL &\npgvector Store"),
        (90, "Gemini 2.0 Flash\n& Embeddings"),
    ]

    # Draw participant boxes and lifelines
    for x, label in participants:
        box = FancyBboxPatch((x - 6.8, 86.5), 13.6, 8.0, boxstyle="round,pad=0.3,rounding_size=0.8",
                             facecolor=COLOR_FILL_HEADER, edgecolor=COLOR_BORDER, linewidth=1.5)
        ax.add_patch(box)
        ax.text(x, 90.5, label, ha='center', va='center', fontsize=8.0, fontweight='bold', color=COLOR_FG)
        # Lifeline
        ax.plot([x, x], [86.5, 8], color=COLOR_BORDER, linestyle='--', linewidth=1.1, zorder=1)

    # Activation boxes
    def draw_activation(x, y_top, y_bottom):
        ax.add_patch(Rectangle((x - 0.9, y_bottom), 1.8, y_top - y_bottom, facecolor=COLOR_BG, edgecolor=COLOR_BORDER, lw=1.2, zorder=2))

    draw_activation(10, 84, 12)
    draw_activation(26, 83, 14)
    draw_activation(42, 80, 75)
    draw_activation(58, 73, 20)
    draw_activation(74, 71, 65)
    draw_activation(90, 62, 53)
    draw_activation(74, 49, 44)
    draw_activation(74, 26, 21)

    messages = [
        (83, 10, 26, "1. POST /api/v1/assessments/generate {course, topic, bloom}", False, False),
        (79, 26, 42, "2. Validate RS256 Bearer JWT token & RBAC", False, False),
        (76, 42, 26, "3. Token Valid (role='student', verified)", False, True),
        (73, 26, 58, "4. dispatch_assessment_generation(request)", False, False),
        (70, 58, 74, "5. SELECT chunks ORDER BY embedding <=> query_vec", False, False),
        (66, 74, 58, "6. Return top-K syllabus passages (similarity >= 0.75)", False, True),
        (62, 58, 90, "7. Invoke LangGraph assessment synthesis prompt", False, False),
        (54, 90, 58, "8. Return candidate MCQs with step-by-step LaTeX proofs", False, True),
        (50, 58, 58, "9. Self-Audit: Verify distractors & KaTeX grammar", True, False),
        (46, 58, 74, "10. INSERT INTO assessment_sessions & questions", False, False),
        (43, 74, 58, "11. Session record persisted (UUID)", False, True),
        (39, 58, 26, "12. Return validated assessment payload", False, True),
        (36, 26, 10, "13. 200 OK: Deliver quiz with KaTeX formulas to client", False, True),
        (30, 10, 26, "14. POST /api/v1/assessments/{id}/submit {answers}", False, False),
        (27, 26, 58, "15. evaluate_submission(answers)", False, False),
        (24, 58, 74, "16. UPDATE session score & recompute topic mastery", False, False),
        (20, 58, 26, "17. Return diagnostic feedback & weakness radar", False, True),
        (16, 26, 10, "18. Render SVG Topic Mastery Radar & 1-click drill", False, True),
    ]

    for y, x1, x2, txt, is_self, is_ret in messages:
        if is_self:
            ax.plot([x1, x1 + 5, x1 + 5, x1], [y, y, y - 2.5, y - 2.5], color=COLOR_BORDER, lw=1.3)
            ax.annotate('', xy=(x1, y - 2.5), xytext=(x1 + 1.5, y - 2.5),
                        arrowprops=dict(facecolor=COLOR_BORDER, edgecolor='none', width=1.0, headwidth=4.0, headlength=5.0))
            ax.text(x1 + 6, y - 1.25, txt, ha='left', va='center', fontsize=7.6, fontweight='bold', color=COLOR_FG)
        else:
            ls = '--' if is_ret else '-'
            ax.plot([x1, x2], [y, y], color=COLOR_BORDER, linestyle=ls, lw=1.3, zorder=3)
            direction = 1 if x2 > x1 else -1
            ax.annotate('', xy=(x2, y), xytext=(x2 - direction * 1.5, y),
                        arrowprops=dict(facecolor=COLOR_BORDER, edgecolor='none', width=1.0, headwidth=4.5, headlength=5.5))
            mid_x = (x1 + x2) / 2
            ax.text(mid_x, y + 1.1, txt, ha='center', va='bottom', fontsize=7.6,
                    fontweight='bold' if not is_ret else 'normal', color=COLOR_FG)

    return save_bw_diagram(fig, "diagram_fig4_4_sequence_diagram.png")

# ==============================================================================
# 6. FIGURE 4.5: UML CLASS DIAGRAM (BLACK & WHITE)
# ==============================================================================
def generate_class_diagram_bw():
    fig, ax = plt.subplots(figsize=(11.5, 10.5))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor(COLOR_BG)
    ax.set_facecolor(COLOR_BG)

    ax.text(50, 98.2, "Figure 4.5: Class Diagram for the SmartEdu Core Educational Domain",
            ha='center', va='center', fontsize=13, fontweight='bold', color=COLOR_FG)

    def draw_uml_class(x, y, w, h, name, stereotype, attributes, methods):
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=0.6",
                             facecolor=COLOR_BG, edgecolor=COLOR_BORDER, linewidth=1.6)
        ax.add_patch(box)
        # Header banner
        banner_h = 4.0
        b_box = FancyBboxPatch((x, y + h - banner_h), w, banner_h, boxstyle="round,pad=0.2,rounding_size=0.6",
                               facecolor=COLOR_FILL_HEADER, edgecolor=COLOR_BORDER, linewidth=1.2)
        ax.add_patch(b_box)
        if stereotype:
            ax.text(x + w/2, y + h - 1.3, f"<<{stereotype}>>", ha='center', va='center',
                    fontsize=7.2, fontstyle='italic', color=COLOR_MUTED_TEXT)
        ax.text(x + w/2, y + h - (2.7 if stereotype else 2.0), name, ha='center', va='center',
                fontsize=8.8, fontweight='bold', color=COLOR_FG)

        # Attributes section
        curr_y = y + h - banner_h - 1.6
        for attr in attributes:
            ax.text(x + 1.2, curr_y, attr, ha='left', va='center', fontsize=7.5, color=COLOR_FG)
            curr_y -= 1.6

        # Divider line
        div_y = y + len(methods) * 1.6 + 1.2
        ax.plot([x, x + w], [div_y, div_y], color=COLOR_BORDER, lw=1.0)

        # Methods section
        m_y = div_y - 1.4
        for m in methods:
            ax.text(x + 1.2, m_y, m, ha='left', va='center', fontsize=7.5, fontweight='bold', color=COLOR_FG)
            m_y -= 1.6

    # 8 Core Classes
    classes = [
        (4, 73, 27, 21, "User", "Entity", [
            "- id: UUID",
            "- reg_no_emp_id: String",
            "- email: String",
            "- password_hash: String",
            "- role: RoleEnum",
            "- is_active: Boolean"
        ], [
            "+ verify_password(raw_pwd): bool",
            "+ issue_access_token(): str",
            "+ has_permission(scope): bool"
        ]),

        (35, 73, 29, 21, "CourseCommandCenter", "AggregateRoot", [
            "- course_id: UUID",
            "- course_code: String",
            "- title: String",
            "- credit_hours: Integer",
            "- syllabus_vault: VaultRef"
        ], [
            "+ get_enrolled_roster(): list[User]",
            "+ calculate_attendance_dial(): float",
            "+ get_active_assignments(): list"
        ]),

        (68, 73, 28, 21, "DocumentIngestionVault", "Service", [
            "- vault_id: UUID",
            "- storage_engine: FileVault",
            "- sha256_registry: dict"
        ], [
            "+ ingest_syllabus(file_bytes): UUID",
            "+ compute_sha256(data): str",
            "+ extract_layout(pdf_file): list[str]",
            "+ generate_sliding_chunks(): list"
        ]),

        (4, 43, 27, 24, "AttendanceGuardService", "DomainService", [
            "- attendance_repo: IAttendanceRepo",
            "- compliance_threshold: float = 75.0"
        ], [
            "+ record_roll_call(slot_id, list): void",
            "+ compute_cumulative_pct(stud_id): float",
            "+ evaluate_75pct_guard(stud_id): bool",
            "+ calculate_recovery_classes(stud_id): int"
        ]),

        (35, 43, 29, 24, "AssessmentGeneratorService", "DomainService", [
            "- langgraph_engine: CyclicGraph",
            "- gemini_client: Gemini20Flash",
            "- katex_verifier: KaTeXProofParser"
        ], [
            "+ generate_practice_quiz(topic, bloom): Quiz",
            "+ audit_distractor_plausibility(opts): float",
            "+ verify_latex_proof(equation): bool",
            "+ serialize_bloom_rubric(payload): JSON"
        ]),

        (68, 43, 28, 24, "VectorRepository", "Infrastructure", [
            "- db_session: AsyncSession",
            "- embedding_model: TextEmbedding004"
        ], [
            "+ similarity_search(vec, top_k): list",
            "+ upsert_chunk_embeddings(chunks): void",
            "+ cosine_distance_filter(threshold): list"
        ]),

        (4, 12, 42, 24, "IntelligentWeeklyTimetableEngine", "DomainService", [
            "- scheduling_repo: IScheduleRepo",
            "- space_finder: DynamicSpaceFinder"
        ], [
            "+ build_student_schedule(student_id): WeeklyMatrix",
            "+ detect_slot_conflicts(course_id, room_id): bool",
            "+ query_vacant_rooms(day, timeslot): list[Room]",
            "+ place_90min_hold(room_id, student_id): Reservation"
        ]),

        (50, 12, 46, 24, "TopicMasteryEvaluator", "DomainService", [
            "- assessment_repo: IAssessmentRepo",
            "- mastery_thresholds: dict = {Strong:75, Mod:50}"
        ], [
            "+ evaluate_student_submission(session_id, answers): Score",
            "+ compute_topic_mastery_vector(student_id, course): dict",
            "+ render_svg_mastery_radar(mastery_vector): SVGPayload",
            "+ recommend_remedial_drills(weak_topics): DrillPlan"
        ])
    ]

    for x, y, w, h, name, st, attrs, meths in classes:
        draw_uml_class(x, y, w, h, name, st, attrs, meths)

    # Dependency connectors
    def draw_uml_arrow(x1, y1, x2, y2):
        ax.plot([x1, x2], [y1, y2], color=COLOR_BORDER, linestyle='--', lw=1.3, zorder=2)
        direction = 1 if x2 > x1 else -1
        ax.annotate('', xy=(x2, y2), xytext=(x2 - direction * 1.5, y2),
                    arrowprops=dict(facecolor=COLOR_BORDER, edgecolor='none', width=0.8, headwidth=4.0, headlength=5.0))

    draw_uml_arrow(31, 83.5, 35, 83.5)
    draw_uml_arrow(64, 83.5, 68, 83.5)
    draw_uml_arrow(82, 73, 82, 67)
    draw_uml_arrow(35, 73, 20, 67)
    draw_uml_arrow(49.5, 73, 49.5, 67)
    draw_uml_arrow(64, 55, 68, 55)
    draw_uml_arrow(49.5, 43, 60, 36)
    draw_uml_arrow(20, 36, 20, 43)

    return save_bw_diagram(fig, "diagram_fig4_5_uml_classes.png")

def main():
    print("=" * 80)
    print("GENERATING 6 PURE BLACK & WHITE ACADEMIC DIAGRAMS FOR SMARTEDU")
    print("=" * 80)
    generate_use_case_bw()
    generate_architecture_bw()
    generate_erd_bw()
    generate_langgraph_bw()
    generate_sequence_bw()
    generate_class_diagram_bw()
    print("=" * 80)
    print("SUCCESS: ALL 6 BLACK & WHITE DIAGRAMS GENERATED IN scripts/diagrams/")
    print("=" * 80)

if __name__ == "__main__":
    main()
