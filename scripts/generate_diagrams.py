"""High-Resolution Publication-Quality Academic Diagram Generator for SmartEdu.

Generates 6 professional, 300 DPI diagrams strictly adhering to COMSATS FYP standards:
1. Figure 3.1: Use Case Diagram for SmartEdu
2. Figure 4.1: Layered System Architecture of SmartEdu
3. Figure 4.2: Document Ingestion and RAG Indexing Process Flow
4. Figure 4.3: Grounded AI Assessment Generation Pipeline (Multi-Node LangGraph)
5. Figure 4.4: Sequence Diagram for Assessment Generation and Real-Time Evaluation
6. Figure 4.5: Entity-Relationship Diagram (ERD) / Core Domain Class Diagram for SmartEdu
"""

import os
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Arrow, Polygon

DIAGRAMS_DIR = Path(r"c:\black_paper\Projects\smart-education-platform\scripts\diagrams")
DIAGRAMS_DIR.mkdir(parents=True, exist_ok=True)

# Common styling constants
FONT_FAMILY = "sans-serif"
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['font.family'] = FONT_FAMILY

COLOR_PRIMARY = "#1e3a8a"      # Navy blue
COLOR_PRIMARY_LIGHT = "#eff6ff"# Light ice blue
COLOR_SECONDARY = "#0d9488"    # Teal
COLOR_SECONDARY_LIGHT = "#f0fdfa"
COLOR_ACCENT = "#d97706"       # Amber
COLOR_ACCENT_LIGHT = "#fffbeb"
COLOR_DARK = "#1e293b"         # Slate dark
COLOR_LIGHT = "#f8fafc"        # Off-white / light slate
COLOR_BORDER = "#64748b"       # Muted slate border
COLOR_CARD_BG = "#ffffff"      # Pure white
COLOR_ACTOR = "#475569"        # Actor gray

def save_diagram(fig, filename):
    out_path = DIAGRAMS_DIR / filename
    fig.tight_layout()
    fig.savefig(out_path, dpi=300, bbox_inches='tight', pad_inches=0.15)
    plt.close(fig)
    print(f"Generated diagram: {out_path} ({out_path.stat().st_size} bytes)")
    return out_path

# ==============================================================================
# DIAGRAM 1: FIGURE 3.1 USE CASE DIAGRAM
# ==============================================================================
def generate_use_case_diagram():
    fig, ax = plt.subplots(figsize=(10, 9.5))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Background canvas
    fig.patch.set_facecolor('#ffffff')
    ax.set_facecolor('#ffffff')

    # System boundary box
    sys_box = FancyBboxPatch((24, 4), 52, 92, boxstyle="round,pad=1.0,rounding_size=1.5",
                             facecolor="#f8fafc", edgecolor="#334155", linewidth=2.0, linestyle="--")
    ax.add_patch(sys_box)
    ax.text(50, 93, "System Boundary: SmartEdu Platform", ha='center', va='center',
            fontsize=12, fontweight='bold', color='#1e293b')

    # Helper function to draw actor
    def draw_actor(x, y, label, role_tag=""):
        # Head
        head = Circle((x, y + 3.2), 1.6, facecolor='#ffffff', edgecolor='#1e3a8a', linewidth=2.0)
        ax.add_patch(head)
        # Body
        ax.plot([x, x], [y + 1.6, y - 1.8], color='#1e3a8a', lw=2.0)
        # Arms
        ax.plot([x - 2.2, x + 2.2], [y + 0.5, y + 0.5], color='#1e3a8a', lw=2.0)
        # Legs
        ax.plot([x, x - 2.0], [y - 1.8, y - 4.5], color='#1e3a8a', lw=2.0)
        ax.plot([x, x + 2.0], [y - 1.8, y - 4.5], color='#1e3a8a', lw=2.0)
        # Label
        ax.text(x, y - 6.2, label, ha='center', va='top', fontsize=9, fontweight='bold', color='#0f172a')
        if role_tag:
            ax.text(x, y - 8.2, role_tag, ha='center', va='top', fontsize=7.5, fontstyle='italic', color='#475569')

    # Draw Actors
    draw_actor(10, 78, "Student", "(Primary Learner)")
    draw_actor(10, 36, "Faculty / Lecturer", "(Academic Staff)")
    draw_actor(90, 78, "Campus Admin", "(Operations / Registrar)")
    draw_actor(90, 48, "Autonomous AI", "(Gemini / LangGraph)")
    draw_actor(90, 20, "Visitor / Guest", "(Public User)")

    # Use Case Ovals inside boundary
    use_cases = [
        # (id, x, y, title, w, h)
        (1, 50, 87, "UC-01: Universal SSO & RBAC Authentication", 36, 4.2),
        (2, 50, 80, "UC-02: Navigate Student Academic Cockpit", 34, 4.0),
        (3, 50, 73, "UC-03: Ingest Syllabi & Lecture Vault (.pdf/.docx)", 36, 4.2),
        (4, 50, 65, "UC-04: Generate Grounded Practice Assessment", 35, 4.0),
        (5, 50, 57, "UC-05: Evaluate Assessment & Render KaTeX Proofs", 37, 4.2),
        (6, 50, 49, "UC-06: Mark Digital Attendance & 75% Guard Alert", 36, 4.2),
        (7, 50, 41, "UC-07: Query Dynamic Space Finder & Study Rooms", 36, 4.0),
        (8, 50, 33, "UC-08: View Real-Time Commuter Transit Telemetry", 36, 4.0),
        (9, 50, 25, "UC-09: Explore Campus Wayfinding & Directory", 34, 4.0),
        (10, 50, 18, "UC-10: Browse Marquee Events & Sports Brackets", 35, 4.0),
        (11, 50, 10, "UC-11: Resolve Room Conflicts & Manage Facility", 36, 4.0),
    ]

    for u_id, x, y, title, w, h in use_cases:
        oval = patches.Ellipse((x, y), w, h, facecolor="#eff6ff", edgecolor="#2563eb", linewidth=1.5)
        ax.add_patch(oval)
        ax.text(x, y, title, ha='center', va='center', fontsize=8, fontweight='bold', color='#1e3a8a')

    # Association Lines (Actor to Use Cases)
    def draw_assoc(x1, y1, x2, y2, ls='-', col='#64748b'):
        ax.plot([x1, x2], [y1, y2], color=col, linestyle=ls, linewidth=1.2, zorder=1)

    # Student lines
    draw_assoc(12, 78, 32, 87) # to UC-01
    draw_assoc(12, 78, 33, 80) # to UC-02
    draw_assoc(12, 76, 32, 73) # to UC-03
    draw_assoc(12, 74, 32, 65) # to UC-04
    draw_assoc(12, 72, 31, 57) # to UC-05
    draw_assoc(12, 70, 32, 41) # to UC-07
    draw_assoc(12, 68, 32, 33) # to UC-08
    draw_assoc(12, 66, 33, 25) # to UC-09

    # Faculty lines
    draw_assoc(12, 38, 32, 87) # to UC-01
    draw_assoc(12, 36, 32, 73) # to UC-03
    draw_assoc(12, 35, 32, 49) # to UC-06
    draw_assoc(12, 34, 32, 41) # to UC-07
    draw_assoc(12, 32, 33, 25) # to UC-09

    # Admin lines
    draw_assoc(88, 78, 68, 87) # to UC-01
    draw_assoc(88, 76, 68, 49) # to UC-06
    draw_assoc(88, 74, 68, 18) # to UC-10
    draw_assoc(88, 72, 68, 10) # to UC-11

    # AI Subsystem lines
    draw_assoc(88, 50, 68, 73, ls='--', col='#0d9488') # to UC-03
    draw_assoc(88, 48, 68, 65, ls='--', col='#0d9488') # to UC-04
    draw_assoc(88, 46, 68, 57, ls='--', col='#0d9488') # to UC-05

    # Visitor lines
    draw_assoc(88, 22, 68, 33) # to UC-08
    draw_assoc(88, 20, 67, 25) # to UC-09
    draw_assoc(88, 18, 68, 18) # to UC-10

    # Include / Extend relationship annotations
    ax.annotate("<<include>> SHA-256", xy=(46, 73), xytext=(36, 70),
                arrowprops=dict(arrowstyle="->", color="#0d9488", lw=1.0, ls=":"),
                fontsize=7, color="#0f766e", fontweight='bold')
    ax.annotate("<<extend>> Mastery Radar", xy=(54, 57), xytext=(60, 61),
                arrowprops=dict(arrowstyle="->", color="#b45309", lw=1.0, ls=":"),
                fontsize=7, color="#b45309", fontweight='bold')

    return save_diagram(fig, "diagram_fig3_1_use_case.png")

# ==============================================================================
# DIAGRAM 2: FIGURE 4.1 LAYERED SYSTEM ARCHITECTURE
# ==============================================================================
def generate_architecture_diagram():
    fig, ax = plt.subplots(figsize=(10.5, 10.5))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    # Draw Title Header
    ax.text(50, 97.5, "SmartEdu: High-Performance Distributed System Architecture",
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0f172a')

    # 6 Layers definition: (y_bottom, height, title, bg_color, border_color)
    layers = [
        (83.5, 12, "Layer 1: Presentation & Client Gateway Layer (SPA / Mobile PWA)", "#f0f9ff", "#0284c7"),
        (67.5, 13.5, "Layer 2: API Gateway & Security Ingress Layer (FastAPI / ASGI)", "#f8fafc", "#475569"),
        (47.5, 17.5, "Layer 3: Core Academic Application Microservice Mesh", "#f0fdf4", "#16a34a"),
        (29.5, 15.5, "Layer 4: AI & Workflow Orchestration Pipeline Layer", "#faf5ff", "#9333ea"),
        (13.5, 13.5, "Layer 5: Data Persistence & Vector Storage Layer (PostgreSQL 16 + pgvector)", "#eff6ff", "#2563eb"),
        (2.0, 9.0, "Layer 6: Infrastructure, Telemetry & Observability Envelope", "#fff7ed", "#ea580c")
    ]

    for y_b, h, title, bg, border in layers:
        box = FancyBboxPatch((4, y_b), 92, h, boxstyle="round,pad=0.8,rounding_size=1.2",
                             facecolor=bg, edgecolor=border, linewidth=1.5)
        ax.add_patch(box)
        ax.text(6, y_b + h - 2.2, title, ha='left', va='center', fontsize=9.5, fontweight='bold', color='#1e293b')

    # Layer 1 Components
    l1_components = [
        (7, 85, 20, 6.5, "React 19 SPA\nVite + Tailwind CSS", "#e0f2fe", "#0369a1"),
        (29, 85, 20, 6.5, "TanStack Query v5\nCache & Sync Manager", "#e0f2fe", "#0369a1"),
        (51, 85, 20, 6.5, "KaTeX 0.16 Engine\nLaTeX Proof Typesetting", "#e0f2fe", "#0369a1"),
        (73, 85, 20, 6.5, "Recharts Visualizer\nSVG Topic Mastery Radar", "#e0f2fe", "#0369a1"),
    ]
    for x, y, w, h, txt, bg, bc in l1_components:
        c_box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=0.8", facecolor=bg, edgecolor=bc, linewidth=1.0)
        ax.add_patch(c_box)
        ax.text(x + w/2, y + h/2, txt, ha='center', va='center', fontsize=7.5, fontweight='bold', color='#0c4a6e')

    # Layer 2 Components
    l2_components = [
        (7, 69, 16.5, 7.5, "Universal Gateway\nRouting & Ingress", "#f1f5f9", "#334155"),
        (25.5, 69, 16.5, 7.5, "RS256 JWT Auth\nPublic Key Verifier", "#f1f5f9", "#334155"),
        (44, 69, 16.5, 7.5, "Argon2id Hashing\nCredential Security", "#f1f5f9", "#334155"),
        (62.5, 69, 16.5, 7.5, "RBAC Interceptor\nRole Permissions", "#f1f5f9", "#334155"),
        (81, 69, 12, 7.5, "Rate Limiter\nSliding Window", "#f1f5f9", "#334155"),
    ]
    for x, y, w, h, txt, bg, bc in l2_components:
        c_box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=0.8", facecolor=bg, edgecolor=bc, linewidth=1.0)
        ax.add_patch(c_box)
        ax.text(x + w/2, y + h/2, txt, ha='center', va='center', fontsize=7.5, fontweight='bold', color='#1e293b')

    # Layer 3 Components (Microservices)
    l3_components = [
        (7, 55, 20, 6.5, "Identity Service\nSSO, Sessions, Audit", "#dcfce7", "#15803d"),
        (29, 55, 20, 6.5, "Academic Service\nCourses, Enrolls, Grades", "#dcfce7", "#15803d"),
        (51, 55, 20, 6.5, "Learning Service\nVault, Document Parser", "#dcfce7", "#15803d"),
        (73, 55, 20, 6.5, "Assessment Service\nQuiz Gen & Evaluation", "#dcfce7", "#15803d"),
        (7, 49, 20, 5.0, "Attendance Service\n75% Guard Telemetry", "#dcfce7", "#15803d"),
        (29, 49, 20, 5.0, "Scheduling Service\nWeekly Timetable Engine", "#dcfce7", "#15803d"),
        (51, 49, 20, 5.0, "Facility Service\nDynamic Space Finder", "#dcfce7", "#15803d"),
        (73, 49, 20, 5.0, "Platform Service\nTransit, Events & Maps", "#dcfce7", "#15803d"),
    ]
    for x, y, w, h, txt, bg, bc in l3_components:
        c_box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=0.8", facecolor=bg, edgecolor=bc, linewidth=1.0)
        ax.add_patch(c_box)
        ax.text(x + w/2, y + h/2, txt, ha='center', va='center', fontsize=7.2, fontweight='bold', color='#14532d')

    # Layer 4 Components (AI Pipeline)
    l4_components = [
        (7, 31, 20, 9.5, "LangGraph Cyclic Graph\nMulti-Node State Machine\nAssessment Coordinator", "#f3e8ff", "#7e22ce"),
        (29, 31, 20, 9.5, "Google Gemini 2.0 Flash\nSub-Second Reasoning\nBloom's MCQ Generation", "#f3e8ff", "#7e22ce"),
        (51, 31, 20, 9.5, "Google text-embedding-004\n768-dim Vector Embeddings\nCosine Similarity Mapping", "#f3e8ff", "#7e22ce"),
        (73, 31, 20, 9.5, "PyMuPDF (fitz) & DOCX\nBinary Layout Extraction\n500/50 Token Chunking", "#f3e8ff", "#7e22ce"),
    ]
    for x, y, w, h, txt, bg, bc in l4_components:
        c_box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=0.8", facecolor=bg, edgecolor=bc, linewidth=1.0)
        ax.add_patch(c_box)
        ax.text(x + w/2, y + h/2, txt, ha='center', va='center', fontsize=7.2, fontweight='bold', color='#581c87')

    # Layer 5 Components (Storage)
    l5_components = [
        (7, 15, 27, 8.0, "PostgreSQL 16 Relational Core\nACID Multi-Tenant Schemas\nUsers, Courses, Timetables, Grades", "#dbeafe", "#1d4ed8"),
        (36, 15, 27, 8.0, "pgvector Extension Index\nHNSW Vector Nearest Neighbor\nCosine Distance Document Match", "#dbeafe", "#1d4ed8"),
        (65, 15, 28, 8.0, "Subject Document Ingestion Vault\nBinary Storage with SHA-256 Deduplication\nSyllabi, Slide Decks, Past Papers", "#dbeafe", "#1d4ed8"),
    ]
    for x, y, w, h, txt, bg, bc in l5_components:
        c_box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=0.8", facecolor=bg, edgecolor=bc, linewidth=1.0)
        ax.add_patch(c_box)
        ax.text(x + w/2, y + h/2, txt, ha='center', va='center', fontsize=7.2, fontweight='bold', color='#1e3a8a')

    # Layer 6 Components (Infrastructure)
    l6_components = [
        (7, 3.2, 27, 5.0, "Docker Container Engine\nAlpine Linux Microservices", "#ffedd5", "#c2410c"),
        (36, 3.2, 27, 5.0, "Tamper-Evident Audit Trails\nStructured JSON Log Streams", "#ffedd5", "#c2410c"),
        (65, 3.2, 28, 5.0, "Health Probes & Metrics\nReadiness & Liveness Endpoints", "#ffedd5", "#c2410c"),
    ]
    for x, y, w, h, txt, bg, bc in l6_components:
        c_box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=0.8", facecolor=bg, edgecolor=bc, linewidth=1.0)
        ax.add_patch(c_box)
        ax.text(x + w/2, y + h/2, txt, ha='center', va='center', fontsize=7.2, fontweight='bold', color='#9a3412')

    # Inter-layer Connection Arrows
    arrow_props = dict(facecolor='#475569', edgecolor='none', width=1.0, headwidth=4.0, headlength=5.0)
    for x_arr in [20, 50, 80]:
        ax.annotate('', xy=(x_arr, 83.5), xytext=(x_arr, 81.0), arrowprops=arrow_props)
        ax.annotate('', xy=(x_arr, 67.5), xytext=(x_arr, 65.0), arrowprops=arrow_props)
        ax.annotate('', xy=(x_arr, 47.5), xytext=(x_arr, 45.0), arrowprops=arrow_props)
        ax.annotate('', xy=(x_arr, 29.5), xytext=(x_arr, 27.0), arrowprops=arrow_props)
        ax.annotate('', xy=(x_arr, 13.5), xytext=(x_arr, 11.0), arrowprops=arrow_props)

    return save_diagram(fig, "diagram_fig4_1_architecture.png")

# ==============================================================================
# DIAGRAM 3: FIGURE 4.2 DOCUMENT INGESTION & RAG PROCESS FLOW
# ==============================================================================
def generate_ingestion_flow_diagram():
    fig, ax = plt.subplots(figsize=(9.5, 11.0))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    ax.text(50, 98, "Document Ingestion and Vector RAG Indexing Process Flow",
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0f172a')

    # Node drawing helper
    def draw_node(x, y, w, h, title, subtext, bg="#ffffff", border="#2563eb", is_decision=False):
        if is_decision:
            # Diamond
            poly = Polygon([[x, y + h/2], [x + w/2, y + h], [x + w, y + h/2], [x + w/2, y]],
                           facecolor=bg, edgecolor=border, linewidth=1.5)
            ax.add_patch(poly)
            ax.text(x + w/2, y + h/2 + 0.8, title, ha='center', va='center', fontsize=8, fontweight='bold', color='#1e293b')
            ax.text(x + w/2, y + h/2 - 1.2, subtext, ha='center', va='center', fontsize=7, color='#475569')
        else:
            box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.0",
                                 facecolor=bg, edgecolor=border, linewidth=1.5)
            ax.add_patch(box)
            ax.text(x + w/2, y + h/2 + (0.9 if subtext else 0), title, ha='center', va='center',
                    fontsize=8.5, fontweight='bold', color='#1e293b')
            if subtext:
                ax.text(x + w/2, y + h/2 - 1.2, subtext, ha='center', va='center', fontsize=7, color='#475569')

    # Draw Nodes in vertical flow
    # 1. Upload
    draw_node(25, 89, 50, 6.0, "1. Syllabus / Lecture Upload", "Student or Faculty uploads .pdf, .docx, or .pptx", bg="#f0f9ff", border="#0284c7")

    # 2. SHA-256 Digest
    draw_node(25, 79, 50, 6.0, "2. Cryptographic Integrity Check", "Compute SHA-256 binary hash digest", bg="#f8fafc", border="#475569")

    # 3. Decision: Duplicate?
    draw_node(27.5, 66, 45, 9.0, "3. SHA-256 Exists?", "Query PostgreSQL documents table", bg="#fffbeb", border="#d97706", is_decision=True)

    # 3a. Duplicate Branch (Right)
    draw_node(76, 67.5, 21, 6.0, "Reuse Cached Document", "Link existing ID (0 re-embed)", bg="#fef2f2", border="#ef4444")

    # 4. Binary Storage Vault
    draw_node(25, 55, 50, 6.0, "4. Persist Document Binary", "Save to Subject Ingestion Vault storage", bg="#f0fdf4", border="#16a34a")

    # 5. Extraction Engine
    draw_node(25, 45, 50, 6.0, "5. Layout Analysis & Text Extraction", "PyMuPDF (fitz) for PDF | python-docx for DOCX", bg="#f5f3ff", border="#8b5cf6")

    # 6. Semantic Chunking
    draw_node(25, 35, 50, 6.0, "6. Semantic Sliding-Window Chunking", "500 tokens per chunk with 50-token overlap", bg="#f5f3ff", border="#8b5cf6")

    # 7. Dense Embedding
    draw_node(25, 25, 50, 6.0, "7. Dense Vector Embedding Generation", "Google text-embedding-004 API (768-dim float32)", bg="#eff6ff", border="#2563eb")

    # 8. pgvector Upsertion
    draw_node(25, 15, 50, 6.0, "8. pgvector Indexing in PostgreSQL", "Store text + embedding (HNSW cosine similarity index)", bg="#eff6ff", border="#2563eb")

    # 9. Completion Event
    draw_node(25, 5, 50, 6.0, "9. Status: Ready for Self-Learning", "Emit DOCUMENT_INDEXED event to Course Workspace", bg="#f0fdf4", border="#16a34a")

    # Arrows
    arrow_kw = dict(facecolor='#1e293b', edgecolor='none', width=1.2, headwidth=4.5, headlength=6.0)

    ax.annotate('', xy=(50, 85), xytext=(50, 89), arrowprops=arrow_kw)
    ax.annotate('', xy=(50, 75), xytext=(50, 79), arrowprops=arrow_kw)
    ax.annotate('', xy=(50, 61), xytext=(50, 66), arrowprops=arrow_kw) # Decision Yes/No
    ax.text(51.5, 62.5, "No (New)", fontsize=7.5, fontweight='bold', color='#16a34a')

    # Decision -> Right branch
    ax.annotate('', xy=(76, 70.5), xytext=(72.5, 70.5), arrowprops=arrow_kw)
    ax.text(73.0, 72.0, "Yes (Duplicate)", fontsize=7.5, fontweight='bold', color='#dc2626')

    # Duplicate -> loop to End
    ax.plot([86.5, 86.5, 75], [67.5, 8.0, 8.0], color='#ef4444', linestyle='--', lw=1.2)
    ax.annotate('', xy=(75, 8.0), xytext=(77, 8.0), arrowprops=dict(facecolor='#ef4444', edgecolor='none', width=1.0, headwidth=4.0))

    ax.annotate('', xy=(50, 51), xytext=(50, 55), arrowprops=arrow_kw)
    ax.annotate('', xy=(50, 41), xytext=(50, 45), arrowprops=arrow_kw)
    ax.annotate('', xy=(50, 31), xytext=(50, 35), arrowprops=arrow_kw)
    ax.annotate('', xy=(50, 21), xytext=(50, 25), arrowprops=arrow_kw)
    ax.annotate('', xy=(50, 11), xytext=(50, 15), arrowprops=arrow_kw)

    return save_diagram(fig, "diagram_fig4_2_ingestion_flow.png")

# ==============================================================================
# DIAGRAM 4: FIGURE 4.3 GROUNDED AI ASSESSMENT PIPELINE (LANGGRAPH)
# ==============================================================================
def generate_langgraph_pipeline_diagram():
    fig, ax = plt.subplots(figsize=(10.0, 9.5))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    ax.text(50, 97.5, "Grounded AI Assessment Generation Pipeline (Multi-Node LangGraph)",
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0f172a')

    # State Box at top right
    state_box = FancyBboxPatch((66, 78), 30, 16, boxstyle="round,pad=0.6,rounding_size=1.0",
                               facecolor="#f8fafc", edgecolor="#64748b", linewidth=1.2)
    ax.add_patch(state_box)
    ax.text(81, 91.5, "LangGraph AssessmentState", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#1e293b')
    state_items = [
        "• course_id, topic: str",
        "• target_bloom_level: Enum",
        "• retrieved_context: list[str]",
        "• candidate_mcqs: list[dict]",
        "• audit_verdict: bool",
        "• retry_counter: int (max 2)",
        "• validated_latex_payload: dict"
    ]
    for idx, item in enumerate(state_items):
        ax.text(68, 88.5 - idx * 1.8, item, ha='left', va='center', fontsize=6.8, color='#334155')

    # Pipeline Nodes (6 Nodes + Start + End)
    # Start
    start_circle = Circle((14, 88), 4.0, facecolor='#16a34a', edgecolor='#14532d', lw=2.0)
    ax.add_patch(start_circle)
    ax.text(14, 88, "START\nRequest", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#ffffff')

    # Node 1: Input Validator
    def draw_graph_node(x, y, w, h, num, title, desc, bg="#f3e8ff", bc="#7e22ce"):
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.0",
                             facecolor=bg, edgecolor=bc, linewidth=1.5)
        ax.add_patch(box)
        ax.text(x + w/2, y + h - 2.2, f"Node {num}: {title}", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#1e293b')
        ax.text(x + w/2, y + h/2 - 1.0, desc, ha='center', va='center', fontsize=7.0, color='#475569')

    # Node 1
    draw_graph_node(24, 83.5, 38, 9.0, "1", "Input Validator & Scope Resolver", "Validates Course ID, Syllabus Topic & Bloom's criteria\nInitializes cyclical execution state")

    # Node 2
    draw_graph_node(24, 69.5, 38, 9.0, "2", "Vector Context Retrieval (RAG)", "Embeds query with text-embedding-004\nQueries pgvector HNSW index (similarity >= 0.75)")

    # Node 3
    draw_graph_node(24, 55.5, 38, 9.0, "3", "Candidate Generator (Gemini 2.0)", "Sub-second reasoning via Google Gemini 2.0 Flash\nSynthesizes 4-option MCQs with KaTeX proofs")

    # Node 4 (Decision Auditor)
    draw_graph_node(24, 40.0, 38, 10.5, "4", "Distractor & Ambiguity Auditor", "Evaluates plausibility of options, eliminates duplicate\nanswers, checks for negative stems and clueing flaws", bg="#fffbeb", bc="#d97706")

    # Node 5
    draw_graph_node(24, 25.0, 38, 9.5, "5", "KaTeX Math Proof & Derivation Verifier", "Parses LaTeX formulas via regex & KaTeX syntax check\nEnsures complete step-by-step mathematical proofs")

    # Node 6
    draw_graph_node(24, 10.0, 38, 9.5, "6", "Final Assessment Assembler", "Serializes validated questions into JSON schema\nPersists assessment session to PostgreSQL")

    # End
    end_circle = Circle((78, 14.75), 4.5, facecolor='#1e3a8a', edgecolor='#0f172a', lw=2.0)
    ax.add_patch(end_circle)
    ax.text(78, 14.75, "FINALIZE\n& Emit", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#ffffff')

    # Edge arrows
    arrow_props = dict(facecolor='#1e293b', edgecolor='none', width=1.2, headwidth=4.5, headlength=6.0)

    ax.annotate('', xy=(24, 88), xytext=(18, 88), arrowprops=arrow_props)
    ax.annotate('', xy=(43, 78.5), xytext=(43, 83.5), arrowprops=arrow_props)
    ax.annotate('', xy=(43, 64.5), xytext=(43, 69.5), arrowprops=arrow_props)
    ax.annotate('', xy=(43, 50.5), xytext=(43, 55.5), arrowprops=arrow_props)

    # Node 4 -> Node 5 (Passed)
    ax.annotate('', xy=(43, 34.5), xytext=(43, 40.0), arrowprops=arrow_props)
    ax.text(44.5, 37.0, "Verdict: Valid (score >= 0.85)", fontsize=7.2, fontweight='bold', color='#16a34a')

    # Node 4 -> Loop back to Node 3 (Retry / Refine)
    ax.plot([24, 16, 16, 24], [45.25, 45.25, 60.0, 60.0], color='#dc2626', linestyle='--', lw=1.5)
    ax.annotate('', xy=(24, 60.0), xytext=(22, 60.0), arrowprops=dict(facecolor='#dc2626', edgecolor='none', width=1.0, headwidth=4.0))
    ax.text(14, 52.5, "Audit Failed\n(Retry <= 2)", ha='center', va='center', fontsize=7.0, fontweight='bold', color='#dc2626')

    # Node 5 -> Node 6
    ax.annotate('', xy=(43, 19.5), xytext=(43, 25.0), arrowprops=arrow_props)

    # Node 6 -> End
    ax.annotate('', xy=(73.5, 14.75), xytext=(62, 14.75), arrowprops=arrow_props)

    return save_diagram(fig, "diagram_fig4_3_langgraph_pipeline.png")

# ==============================================================================
# DIAGRAM 5: FIGURE 4.4 SEQUENCE DIAGRAM
# ==============================================================================
def generate_sequence_diagram():
    fig, ax = plt.subplots(figsize=(10.5, 10.0))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    ax.text(50, 97.5, "Sequence Diagram: Assessment Generation and Real-Time Evaluation",
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0f172a')

    # Participants: (x, name, role)
    participants = [
        (10, "Student\n(Browser SPA)", "#e0f2fe"),
        (26, "Universal Gateway\n(FastAPI / Ingress)", "#f1f5f9"),
        (42, "Identity Service\n(RS256 / RBAC)", "#f8fafc"),
        (58, "Learning Service\n(LangGraph Orchestrator)", "#f3e8ff"),
        (74, "PostgreSQL &\npgvector Store", "#dbeafe"),
        (90, "Google Gemini 2.0\nFlash & Embeddings", "#fef3c7"),
    ]

    # Draw participant boxes and lifelines
    for x, label, bg in participants:
        box = FancyBboxPatch((x - 6.5, 87), 13, 7.5, boxstyle="round,pad=0.3,rounding_size=0.8",
                             facecolor=bg, edgecolor='#334155', linewidth=1.2)
        ax.add_patch(box)
        ax.text(x, 90.75, label, ha='center', va='center', fontsize=7.2, fontweight='bold', color='#0f172a')
        # Lifeline
        ax.plot([x, x], [87, 8], color='#94a3b8', linestyle='--', linewidth=1.0, zorder=1)

    # Activation boxes
    def draw_activation(x, y_top, y_bottom, col="#cbd5e1"):
        ax.add_patch(Rectangle((x - 0.8, y_bottom), 1.6, y_top - y_bottom, facecolor=col, edgecolor='#475569', lw=0.8, zorder=2))

    draw_activation(10, 84, 12, "#bae6fd")
    draw_activation(26, 83, 14, "#e2e8f0")
    draw_activation(42, 80, 75, "#e2e8f0")
    draw_activation(58, 73, 20, "#e9d5ff")
    draw_activation(74, 71, 65, "#bfdbfe")
    draw_activation(90, 62, 53, "#fde68a")
    draw_activation(74, 49, 44, "#bfdbfe")
    draw_activation(74, 26, 21, "#bfdbfe")

    # Sequence Messages: (y, x1, x2, text, is_async, is_return)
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
            # Self-call loop
            ax.plot([x1, x1 + 5, x1 + 5, x1], [y, y, y - 2.5, y - 2.5], color='#475569', lw=1.2)
            ax.annotate('', xy=(x1, y - 2.5), xytext=(x1 + 1.5, y - 2.5),
                        arrowprops=dict(facecolor='#475569', edgecolor='none', width=1.0, headwidth=3.5, headlength=4.5))
            ax.text(x1 + 6, y - 1.25, txt, ha='left', va='center', fontsize=6.8, fontweight='bold', color='#1e293b')
        else:
            ls = '--' if is_ret else '-'
            col = '#0284c7' if is_ret else '#0f172a'
            ax.plot([x1, x2], [y, y], color=col, linestyle=ls, lw=1.2, zorder=3)
            # Arrow head
            direction = 1 if x2 > x1 else -1
            ax.annotate('', xy=(x2, y), xytext=(x2 - direction * 1.5, y),
                        arrowprops=dict(facecolor=col, edgecolor='none', width=1.0, headwidth=4.0, headlength=5.0))
            # Text above line
            mid_x = (x1 + x2) / 2
            ax.text(mid_x, y + 1.0, txt, ha='center', va='bottom', fontsize=6.8,
                    fontweight='bold' if not is_ret else 'normal', color=col)

    return save_diagram(fig, "diagram_fig4_4_sequence_diagram.png")

# ==============================================================================
# DIAGRAM 6: FIGURE 4.5 ENTITY-RELATIONSHIP / CLASS DIAGRAM
# ==============================================================================
def generate_class_erd_diagram():
    fig, ax = plt.subplots(figsize=(11.0, 10.5))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    ax.text(50, 98.0, "Entity-Relationship & Core Domain Class Diagram for SmartEdu",
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0f172a')

    # Entity box drawing helper
    def draw_entity(x, y, w, h, name, fields, bg="#ffffff", bc="#2563eb"):
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=0.8",
                             facecolor=bg, edgecolor=bc, linewidth=1.5)
        ax.add_patch(box)
        # Header banner
        header_h = 3.2
        header_box = FancyBboxPatch((x, y + h - header_h), w, header_h, boxstyle="round,pad=0.3,rounding_size=0.8",
                                   facecolor=bc, edgecolor=bc, linewidth=1.0)
        ax.add_patch(header_box)
        ax.text(x + w/2, y + h - header_h/2, name, ha='center', va='center', fontsize=8.0, fontweight='bold', color='#ffffff')

        # Fields
        for idx, fld in enumerate(fields):
            is_pk = "PK" in fld
            is_fk = "FK" in fld
            col = "#1e3a8a" if is_pk else ("#0f766e" if is_fk else "#334155")
            weight = "bold" if (is_pk or is_fk) else "normal"
            ax.text(x + 1.2, y + h - header_h - 1.6 - idx * 1.6, fld, ha='left', va='center',
                    fontsize=6.5, fontweight=weight, color=col)

    # Entities definition
    entities = [
        # (x, y, w, h, name, fields, bg, bc)
        (4, 76, 20, 18, "USER", [
            "+ user_id: UUID [PK]",
            "+ reg_no_emp_id: str",
            "+ email: str",
            "+ password_hash: str",
            "+ role: RoleEnum",
            "+ department_id: UUID [FK]",
            "+ created_at: datetime"
        ], "#eff6ff", "#1d4ed8"),

        (30, 76, 20, 18, "COURSE", [
            "+ course_id: UUID [PK]",
            "+ course_code: str",
            "+ title: str",
            "+ credit_hours: int",
            "+ department_id: UUID [FK]",
            "+ syllabus_url: str"
        ], "#eff6ff", "#1d4ed8"),

        (56, 76, 20, 18, "DOCUMENT_VAULT", [
            "+ doc_id: UUID [PK]",
            "+ course_id: UUID [FK]",
            "+ file_name: str",
            "+ file_hash_sha256: str",
            "+ storage_path: str",
            "+ uploaded_by: UUID [FK]"
        ], "#f5f3ff", "#7e22ce"),

        (80, 76, 17, 18, "DOCUMENT_CHUNK", [
            "+ chunk_id: UUID [PK]",
            "+ doc_id: UUID [FK]",
            "+ chunk_index: int",
            "+ content_text: text",
            "+ embedding: vector(768)"
        ], "#f5f3ff", "#7e22ce"),

        (4, 46, 20, 18, "ENROLLMENT", [
            "+ enrollment_id: UUID [PK]",
            "+ student_id: UUID [FK]",
            "+ course_id: UUID [FK]",
            "+ semester: str",
            "+ current_grade: str",
            "+ attendance_pct: float"
        ], "#eff6ff", "#1d4ed8"),

        (30, 46, 20, 18, "TIMETABLE_SLOT", [
            "+ slot_id: UUID [PK]",
            "+ course_id: UUID [FK]",
            "+ instructor_id: UUID [FK]",
            "+ room_id: UUID [FK]",
            "+ day_of_week: int",
            "+ start_time: time",
            "+ end_time: time"
        ], "#f0fdf4", "#15803d"),

        (56, 46, 20, 18, "FACILITY_ROOM", [
            "+ room_id: UUID [PK]",
            "+ block_name: str",
            "+ floor: int",
            "+ room_number: str",
            "+ capacity: int",
            "+ amenities: list[str]"
        ], "#f0fdf4", "#15803d"),

        (80, 46, 17, 18, "ATTENDANCE_RECORD", [
            "+ record_id: UUID [PK]",
            "+ slot_id: UUID [FK]",
            "+ student_id: UUID [FK]",
            "+ date: date",
            "+ status: StatusEnum",
            "+ compliance_alert: bool"
        ], "#f0fdf4", "#15803d"),

        (4, 15, 24, 20, "ASSESSMENT_SESSION", [
            "+ session_id: UUID [PK]",
            "+ student_id: UUID [FK]",
            "+ course_id: UUID [FK]",
            "+ target_bloom: BloomEnum",
            "+ total_questions: int",
            "+ score_obtained: float",
            "+ completed_at: datetime"
        ], "#fffbeb", "#b45309"),

        (34, 15, 28, 20, "ASSESSMENT_QUESTION", [
            "+ question_id: UUID [PK]",
            "+ session_id: UUID [FK]",
            "+ stem_text: text",
            "+ options_json: JSON",
            "+ correct_index: int",
            "+ latex_proof: text",
            "+ bloom_taxonomy_level: str"
        ], "#fffbeb", "#b45309"),

        (68, 15, 28, 20, "TOPIC_MASTERY", [
            "+ mastery_id: UUID [PK]",
            "+ student_id: UUID [FK]",
            "+ course_id: UUID [FK]",
            "+ topic_name: str",
            "+ proficiency_percent: float",
            "+ status: MasteryStatusEnum",
            "+ last_evaluated_at: datetime"
        ], "#fffbeb", "#b45309"),
    ]

    for x, y, w, h, name, flds, bg, bc in entities:
        draw_entity(x, y, w, h, name, flds, bg, bc)

    # Relationship connectors with cardinality notations
    def draw_rel(p1, p2, label1="1", label2="N", color="#475569"):
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=color, lw=1.2, zorder=1)
        ax.text(p1[0] + 1.2, p1[1] - 0.5, label1, fontsize=7.5, fontweight='bold', color=color)
        ax.text(p2[0] - 1.8, p2[1] - 0.5, label2, fontsize=7.5, fontweight='bold', color=color)

    # USER 1 -> N ENROLLMENT
    draw_rel((14, 76), (14, 64), "1", "N")
    # COURSE 1 -> N ENROLLMENT
    draw_rel((30, 80), (24, 60), "1", "N")
    # COURSE 1 -> N TIMETABLE_SLOT
    draw_rel((40, 76), (40, 64), "1", "N")
    # FACILITY_ROOM 1 -> N TIMETABLE_SLOT
    draw_rel((56, 55), (50, 55), "1", "N")
    # TIMETABLE_SLOT 1 -> N ATTENDANCE_RECORD
    draw_rel((50, 48), (80, 48), "1", "N")
    # COURSE 1 -> N DOCUMENT_VAULT
    draw_rel((50, 85), (56, 85), "1", "N")
    # DOCUMENT_VAULT 1 -> N DOCUMENT_CHUNK
    draw_rel((76, 85), (80, 85), "1", "N")
    # USER 1 -> N ASSESSMENT_SESSION
    draw_rel((10, 46), (10, 35), "1", "N")
    # ASSESSMENT_SESSION 1 -> N ASSESSMENT_QUESTION
    draw_rel((28, 25), (34, 25), "1", "N")
    # USER 1 -> N TOPIC_MASTERY
    draw_rel((24, 46), (68, 30), "1", "N")

    return save_diagram(fig, "diagram_fig4_5_class_erd.png")

# ==============================================================================
# DIAGRAM 7: FIGURE 4.5 DEDICATED UML CLASS DIAGRAM (SERVICES & DOMAIN)
# ==============================================================================
def generate_uml_class_diagram():
    fig, ax = plt.subplots(figsize=(11.0, 10.0))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    ax.text(50, 98.0, "UML Class Diagram: SmartEdu Core Educational Domain & Microservice Architecture",
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0f172a')

    def draw_uml_class(x, y, w, h, name, stereotype, attributes, methods, bg="#f8fafc", bc="#334155"):
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=0.6",
                             facecolor=bg, edgecolor=bc, linewidth=1.5)
        ax.add_patch(box)
        # Stereotype and Name banner
        banner_h = 3.6
        b_box = FancyBboxPatch((x, y + h - banner_h), w, banner_h, boxstyle="round,pad=0.2,rounding_size=0.6",
                               facecolor=bc, edgecolor=bc, linewidth=1.0)
        ax.add_patch(b_box)
        if stereotype:
            ax.text(x + w/2, y + h - 1.2, f"<<{stereotype}>>", ha='center', va='center',
                    fontsize=6.5, fontstyle='italic', color='#cbd5e1')
        ax.text(x + w/2, y + h - (2.4 if stereotype else 1.8), name, ha='center', va='center',
                fontsize=7.8, fontweight='bold', color='#ffffff')

        # Attributes section
        curr_y = y + h - banner_h - 1.4
        for attr in attributes:
            ax.text(x + 1.0, curr_y, attr, ha='left', va='center', fontsize=6.2, color='#1e293b')
            curr_y -= 1.4

        # Divider line between attributes and methods
        div_y = y + len(methods) * 1.4 + 1.2
        ax.plot([x, x + w], [div_y, div_y], color=bc, lw=0.8)

        # Methods section
        m_y = div_y - 1.2
        for m in methods:
            ax.text(x + 1.0, m_y, m, ha='left', va='center', fontsize=6.2, fontweight='bold', color='#0f766e')
            m_y -= 1.4

    # Classes definition
    classes = [
        # (x, y, w, h, name, stereotype, attrs, methods, bg, bc)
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
        ], "#eff6ff", "#1d4ed8"),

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
        ], "#eff6ff", "#1d4ed8"),

        (68, 73, 28, 21, "DocumentIngestionVault", "Service", [
            "- vault_id: UUID",
            "- storage_engine: FileVault",
            "- sha256_registry: dict"
        ], [
            "+ ingest_syllabus(file_bytes): UUID",
            "+ compute_sha256(data): str",
            "+ extract_layout(pdf_file): list[str]",
            "+ generate_sliding_chunks(): list"
        ], "#f5f3ff", "#7e22ce"),

        (4, 43, 27, 24, "AttendanceGuardService", "DomainService", [
            "- attendance_repo: IAttendanceRepo",
            "- compliance_threshold: float = 75.0"
        ], [
            "+ record_roll_call(slot_id, list): void",
            "+ compute_cumulative_pct(stud_id): float",
            "+ evaluate_75pct_guard(stud_id): bool",
            "+ calculate_recovery_classes(stud_id): int"
        ], "#f0fdf4", "#15803d"),

        (35, 43, 29, 24, "AssessmentGeneratorService", "DomainService", [
            "- langgraph_engine: CyclicGraph",
            "- gemini_client: Gemini20Flash",
            "- katex_verifier: KaTeXProofParser"
        ], [
            "+ generate_practice_quiz(topic, bloom): Quiz",
            "+ audit_distractor_plausibility(opts): float",
            "+ verify_latex_proof(equation): bool",
            "+ serialize_bloom_rubric(payload): JSON"
        ], "#fffbeb", "#b45309"),

        (68, 43, 28, 24, "VectorRepository", "Infrastructure", [
            "- db_session: AsyncSession",
            "- embedding_model: TextEmbedding004"
        ], [
            "+ similarity_search(vec, top_k): list",
            "+ upsert_chunk_embeddings(chunks): void",
            "+ cosine_distance_filter(threshold): list"
        ], "#f5f3ff", "#7e22ce"),

        (4, 12, 42, 24, "IntelligentWeeklyTimetableEngine", "DomainService", [
            "- scheduling_repo: IScheduleRepo",
            "- space_finder: DynamicSpaceFinder"
        ], [
            "+ build_student_schedule(student_id): WeeklyMatrix",
            "+ detect_slot_conflicts(course_id, room_id): bool",
            "+ query_vacant_rooms(day, timeslot): list[Room]",
            "+ place_90min_hold(room_id, student_id): Reservation"
        ], "#f0fdf4", "#15803d"),

        (50, 12, 46, 24, "TopicMasteryEvaluator", "DomainService", [
            "- assessment_repo: IAssessmentRepo",
            "- mastery_thresholds: dict = {Strong:75, Mod:50}"
        ], [
            "+ evaluate_student_submission(session_id, answers): Score",
            "+ compute_topic_mastery_vector(student_id, course): dict",
            "+ render_svg_mastery_radar(mastery_vector): SVGPayload",
            "+ recommend_remedial_drills(weak_topics): DrillPlan"
        ], "#fffbeb", "#b45309")
    ]

    for x, y, w, h, name, st, attrs, meths, bg, bc in classes:
        draw_uml_class(x, y, w, h, name, st, attrs, meths, bg, bc)

    # Inheritance / Dependency connectors
    def draw_uml_arrow(x1, y1, x2, y2, ls='--', col='#475569'):
        ax.plot([x1, x2], [y1, y2], color=col, linestyle=ls, lw=1.2, zorder=2)
        direction = 1 if x2 > x1 else -1
        ax.annotate('', xy=(x2, y2), xytext=(x2 - direction * 1.5, y2),
                    arrowprops=dict(facecolor=col, edgecolor='none', width=0.8, headwidth=3.5, headlength=4.5))

    # User -> CourseCommandCenter dependency
    draw_uml_arrow(31, 83.5, 35, 83.5)
    # CourseCommandCenter -> DocumentIngestionVault
    draw_uml_arrow(64, 83.5, 68, 83.5)
    # DocumentIngestionVault -> VectorRepository
    draw_uml_arrow(82, 73, 82, 67)
    # CourseCommandCenter -> AttendanceGuardService
    draw_uml_arrow(35, 73, 20, 67)
    # CourseCommandCenter -> AssessmentGeneratorService
    draw_uml_arrow(49.5, 73, 49.5, 67)
    # AssessmentGeneratorService -> VectorRepository
    draw_uml_arrow(64, 55, 68, 55)
    # AssessmentGeneratorService -> TopicMasteryEvaluator
    draw_uml_arrow(49.5, 43, 60, 36)
    # IntelligentWeeklyTimetableEngine -> AttendanceGuardService
    draw_uml_arrow(20, 36, 20, 43)

    return save_diagram(fig, "diagram_fig4_5_uml_classes.png")

def main():
    print("=" * 80)
    print("GENERATING 7 HIGH-RESOLUTION ACADEMIC DIAGRAMS FOR SMARTEDU")
    print("=" * 80)
    generate_use_case_diagram()
    generate_architecture_diagram()
    generate_ingestion_flow_diagram()
    generate_langgraph_pipeline_diagram()
    generate_sequence_diagram()
    generate_class_erd_diagram()
    generate_uml_class_diagram()
    print("=" * 80)
    print("SUCCESS: ALL 7 ACADEMIC DIAGRAMS GENERATED IN scripts/diagrams/")
    print("=" * 80)

if __name__ == "__main__":
    main()
