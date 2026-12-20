"""Generate the official final formatted DOCX report for SmartEdu FYP.

Takes the exact template media_1795457912073_d4b8564f.docx and updates
all text, paragraphs, headings, tables, and metadata for SmartEdu,
authored by Ali Hassan & Saba Mustafa, supervised by Ms. Samra Firdous,
preserving 100% of the typography, styles, margins, page breaks, and table formatting.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

TEMPLATE_PATH = Path(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")
OUTPUT_PATH = Path(r"C:\black_paper\Projects\smart-education-platform\SmartEdu_FYP_Final_Report.docx")

def set_cell_text(cell, text: str, bold: bool = False, italic: bool = False, size_pt: float | None = None):
    """Set text in a table cell while preserving font family Arial."""
    if not cell.paragraphs:
        p = cell.add_paragraph()
    else:
        p = cell.paragraphs[0]
        for extra_p in list(cell.paragraphs[1:]):
            p_elem = extra_p._element
            p_elem.getparent().remove(p_elem)
    p.text = ""
    run = p.add_run(text)
    run.font.name = "Arial"
    if bold:
        run.font.bold = True
    if italic:
        run.font.italic = True
    if size_pt:
        run.font.size = Pt(size_pt)

def update_table(table, data: list[list[str]], has_header: bool = True):
    """Update a docx table with new 2D list data, adding or trimming rows."""
    target_row_count = len(data)
    current_row_count = len(table.rows)

    # Adjust row count
    if target_row_count > current_row_count:
        for _ in range(target_row_count - current_row_count):
            table.add_row()
    elif target_row_count < current_row_count:
        for _ in range(current_row_count - target_row_count):
            row_elem = table.rows[-1]._tr
            table._tbl.remove(row_elem)

    # Populate cell contents
    for r_idx, row_data in enumerate(data):
        row = table.rows[r_idx]
        is_header = has_header and (r_idx == 0)
        for c_idx, val in enumerate(row_data):
            if c_idx < len(row.cells):
                cell = row.cells[c_idx]
                set_cell_text(cell, str(val), bold=is_header)

def set_para_text(p, text: str, bold: bool | None = None, italic: bool | None = None, size_pt: float | None = None):
    """Set text in a paragraph while preserving paragraph style and font family Arial."""
    p.text = ""
    run = p.add_run(text)
    run.font.name = "Arial"
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if size_pt is not None:
        run.font.size = Pt(size_pt)

def main():
    print("=" * 80)
    print("GENERATING OFFICIAL SMARTEDU FINAL FYP REPORT (.DOCX)")
    print("=" * 80)
    print(f"Template Source : {TEMPLATE_PATH}")
    print(f"Output Target   : {OUTPUT_PATH}")

    if not TEMPLATE_PATH.exists():
        print(f"Error: Template {TEMPLATE_PATH} does not exist!", file=sys.stderr)
        sys.exit(1)

    doc = docx.Document(str(TEMPLATE_PATH))
    print(f"Loaded template with {len(doc.paragraphs)} paragraphs, {len(doc.tables)} tables, {len(doc.sections)} sections.")

    # =========================================================================
    # 1. FRONT MATTER & PRELIMINARY PAGES
    # =========================================================================
    print("Updating Cover Page, Declaration & Approvals...")

    # Cover Page
    set_para_text(doc.paragraphs[0], "SmartEdu", bold=True, size_pt=22.0)
    set_para_text(doc.paragraphs[1], "An Enterprise-Scale Distributed Academic Platform with Universal Campus Gateway,", bold=False, size_pt=14.0)
    set_para_text(doc.paragraphs[2], "Autonomous Gemini RAG Self-Learning Studio, and Integrated Institutional Governance", bold=False, size_pt=14.0)

    # Table 1: Student Names on Cover Page
    t1_data = [
        ["Ali Hassan", "CIIT/SP23-BCS-000/SWL"],
        ["Saba Mustafa", "CIIT/SP23-BCS-000/SWL"],
        ["", ""]
    ]
    update_table(doc.tables[1], t1_data, has_header=False)

    # Declaration
    set_para_text(doc.paragraphs[10], "DECLARATION", bold=True, size_pt=18.0)
    set_para_text(
        doc.paragraphs[11],
        "We hereby declare that this software, neither whole nor as a part, has been copied out from any source. "
        "It is further declared that we have developed this software and the accompanying report entirely on the basis "
        "of our personal efforts. If any part of this project is proved to be copied out from any source or found to be "
        "a reproduction of some other work, we will stand by the consequences. No portion of the work presented has been "
        "submitted in support of any application for any other degree or qualification of this or any other university or institute of learning."
    )
    # Table 2: Declaration Signatures
    t2_data = [
        ["Ali Hassan", "", "Saba Mustafa"],
        ["____________________", "", "____________________"]
    ]
    update_table(doc.tables[2], t2_data, has_header=False)

    # Certificate of Approval
    set_para_text(doc.paragraphs[14], "CERTIFICATE OF APPROVAL", bold=True, size_pt=18.0)
    set_para_text(
        doc.paragraphs[15],
        "This is to certify that the final year project of BS (CS) “SmartEdu” was developed by ALI HASSAN (CIIT/SP23-BCS-000/SWL), "
        "SABA MUSTAFA (CIIT/SP23-BCS-000/SWL), under the supervision of “Ms. SAMRA FIRDOUS” and that in her opinion it is fully adequate, "
        "in scope and quality, for the degree of Bachelor of Science in Computer Science."
    )
    set_para_text(doc.paragraphs[16], "_____________________________")
    set_para_text(doc.paragraphs[17], "Supervisor")
    set_para_text(doc.paragraphs[18], "Ms. Samra Firdous", bold=True)
    set_para_text(doc.paragraphs[19], "Supervisor")
    set_para_text(doc.paragraphs[20], "Department of Computer Science")
    set_para_text(doc.paragraphs[21], "COMSATS University Islamabad, Sahiwal Campus")

    set_para_text(doc.paragraphs[22], "_____________________________")
    set_para_text(doc.paragraphs[23], "External Examiner")
    set_para_text(doc.paragraphs[24], "Dr.")
    set_para_text(doc.paragraphs[25], "Assistant Professor")
    set_para_text(doc.paragraphs[26], "Department of Computer Science")

    set_para_text(doc.paragraphs[27], "_____________________________")
    set_para_text(doc.paragraphs[28], "Head of Department")
    set_para_text(doc.paragraphs[29], "Dr. Zafar Iqbal Roy", bold=True)
    set_para_text(doc.paragraphs[30], "Assistant Professor / Incharge Department of Computer Science")
    set_para_text(doc.paragraphs[31], "Department of Computer Science")
    set_para_text(doc.paragraphs[32], "COMSATS University Islamabad, Sahiwal Campus")

    # Executive Summary
    set_para_text(doc.paragraphs[33], "Executive Summary", bold=True, size_pt=18.0)
    set_para_text(
        doc.paragraphs[34],
        "SmartEdu is an enterprise-scale distributed academic intelligence and institutional governance platform designed "
        "to eliminate operational friction across university campuses. Modern higher-education ecosystems are plagued by fragmented "
        "systems: timetables are published as unparsed static PDFs, study spaces sit vacant while students wander corridors, "
        "transit shuttles operate without real-time arrival telemetry, and course management tools act as passive file archives rather "
        "than active learning environments. In addition, when students consult commercial AI chatbots for exam preparation, they "
        "face ungrounded hallucinations, unverified grading rubrics, and mathematical errors detached from prescribed institutional syllabi."
    )
    set_para_text(
        doc.paragraphs[35],
        "The core of SmartEdu is structured around twelve microservices and an adaptive single-page web client. At the client perimeter, "
        "the Universal Adaptive Campus Gateway exposes eight core operational modules without login barriers: the Student Academic Cockpit "
        "with color-coded HEC attendance dials (enforcing the mandatory >= 75% examination eligibility cutoff) and eight course sub-cards; "
        "the Intelligent Timetable Engine with moving current-time markers and .ics calendar synchronization; the Dynamic Space Finder with "
        "equipment telemetry across campus blocks and 90-minute reservation holds; Smart Transit fleet tracking with stop-by-stop ETAs; the "
        "Campus Hub directory with live administrative queue token counters and SVG floor blueprints; and the Marquee Events tournament portal."
    )
    set_para_text(
        doc.paragraphs[36],
        "For autonomous student learning, SmartEdu incorporates the AI Self-Learning & Adaptive Assessment Studio. Students ingest course "
        "materials in PDF, DOCX, or PPTX formats into isolated subject vaults protected by SHA-256 deduplication and a strict 100MB quota. "
        "A multi-node cyclical LangGraph workflow orchestrates Google Gemini (gemini-2.0-flash and text-embedding-004) to generate practice "
        "assessments calibrated across Bloom's Taxonomy cognitive tiers. For quantitative questions, the engine authors step-by-step LaTeX "
        "derivations rendered dynamically via KaTeX. Historical submissions update a multi-axis SVG Topic Mastery Radar chart, enabling "
        "1-click adaptive test regeneration that dynamically targets 70% of questions to identified knowledge weaknesses."
    )
    set_para_text(
        doc.paragraphs[37],
        "The platform also integrates comprehensive institutional governance: double-entry general ledger fee accounting satisfying "
        "sum(Debits) == sum(Credits), installment billing, automated late penalties, maker-checker dual authorization on refunds and payroll "
        "runs, and simulated 1Link banking settlements. Security is architected at every tier: RS256 JWT client tokens, Ed25519 inter-service "
        "delegation, Argon2id password hashing, and append-only audit logging. SmartEdu is verified by 1,864 backend test cases, 41 frontend "
        "test suites, clean TypeScript compilation, and comprehensive Playwright browser journeys."
    )

    # Acknowledgment
    set_para_text(doc.paragraphs[38], "Acknowledgment", bold=True, size_pt=18.0)
    set_para_text(
        doc.paragraphs[39],
        "All praise is to Almighty Allah, the Most Beneficent, the Most Merciful, who bestowed upon us a minute portion "
        "of His boundless knowledge, wisdom, and perseverance, enabling us to accomplish this challenging final year project."
    )
    set_para_text(
        doc.paragraphs[40],
        "We are profoundly indebted to our esteemed project supervisor, Ms. Samra Firdous. Without her constant supervision, academic "
        "rigor, insightful advice, and valuable guidance throughout every sprint, the completion of this platform would have been doubtful. "
        "We express our sincere gratitude for her continuous encouragement, intellectual mentorship, and constructive critique."
    )
    set_para_text(
        doc.paragraphs[41],
        "We also extend our heartfelt thanks to Dr. Zafar Iqbal Roy, Head of the Computer Science Department, and all respected faculty "
        "members of COMSATS University Islamabad, Sahiwal Campus, for their guidance throughout our degree. Finally, we thank our beloved "
        "parents and families, whose endless prayers, sacrifices, and unconditional support have been our perpetual source of strength."
    )
    # Table 3: Acknowledgment Signatures
    t3_data = [
        ["Ali Hassan", "", "Saba Mustafa"],
        ["____________________", "", "____________________"]
    ]
    update_table(doc.tables[3], t3_data, has_header=False)

    # Table 4: Abbreviations
    print("Updating Abbreviations Table (Table 4)...")
    abbr_data = [
        ["Abbreviation", "Full Form"],
        ["AES", "Advanced Encryption Standard"],
        ["AI", "Artificial Intelligence"],
        ["AMQP", "Advanced Message Queuing Protocol"],
        ["API", "Application Programming Interface"],
        ["ASCII", "American Standard Code for Information Interchange"],
        ["ASGI", "Asynchronous Server Gateway Interface"],
        ["CRUD", "Create, Read, Update, Delete"],
        ["CSP", "Content Security Policy"],
        ["CSRF", "Cross-Site Request Forgery"],
        ["DAG", "Directed Acyclic Graph"],
        ["DOCX", "Microsoft Word OpenXML Document"],
        ["DPI", "Dots Per Inch"],
        ["E2E", "End-to-End Testing"],
        ["ERD", "Entity Relationship Diagram"],
        ["ERP", "Enterprise Resource Planning"],
        ["ETA", "Estimated Time of Arrival"],
        ["FIDO2", "Fast Identity Online 2"],
        ["FR", "Functional Requirement"],
        ["GL", "General Ledger"],
        ["GPA", "Grade Point Average"],
        ["HEC", "Higher Education Commission of Pakistan"],
        ["HMAC", "Hash-based Message Authentication Code"],
        ["HOD", "Head of Department"],
        ["HTML", "HyperText Markup Language"],
        ["HTTP", "HyperText Transfer Protocol"],
        ["HTTPS", "HyperText Transfer Protocol Secure"],
        ["IDOR", "Insecure Direct Object Reference"],
        ["IEEE", "Institute of Electrical and Electronics Engineers"],
        ["JSON", "JavaScript Object Notation"],
        ["JWT", "JSON Web Token"],
        ["KaTeX", "Fast Math Typesetting Library for the Web"],
        ["LLM", "Large Language Model"],
        ["MCQ", "Multiple Choice Question"],
        ["NFR", "Non-Functional Requirement"],
        ["NIST", "National Institute of Standards and Technology"],
        ["NLP", "Natural Language Processing"],
        ["OCR", "Optical Character Recognition"],
        ["OpenAPI", "Specification for Machine-Readable REST APIs"],
        ["PDF", "Portable Document Format"],
        ["PPTX", "Microsoft PowerPoint OpenXML Presentation"],
        ["PWA", "Progressive Web App"],
        ["RAG", "Retrieval-Augmented Generation"],
        ["RBAC", "Role-Based Access Control"],
        ["REST", "Representational State Transfer"],
        ["RSA", "Rivest–Shamir–Adleman Cryptosystem"],
        ["SHA-256", "Secure Hash Algorithm, 256-bit"],
        ["SPA", "Single Page Application"],
        ["SQL", "Structured Query Language"],
        ["SSE", "Server-Sent Events"],
        ["SVG", "Scalable Vector Graphics"],
        ["UI / UX", "User Interface / User Experience"],
        ["UML", "Unified Modeling Language"],
        ["URL", "Uniform Resource Locator"],
        ["UUID", "Universally Unique Identifier"],
        ["Vite", "Next Generation Frontend Tooling"],
        ["WAL", "Write-Ahead Logging"],
        ["WCAG", "Web Content Accessibility Guidelines"]
    ]
    update_table(doc.tables[4], abbr_data, has_header=True)

    # =========================================================================
    # 2. CHAPTER 1: INTRODUCTION
    # =========================================================================
    print("Updating Chapter 1: Introduction...")
    set_para_text(doc.paragraphs[205], "Chapter 1")
    set_para_text(doc.paragraphs[206], "Introduction")
    set_para_text(doc.paragraphs[208], "1 Introduction")

    set_para_text(
        doc.paragraphs[209],
        "This chapter introduces SmartEdu, an enterprise-scale distributed academic platform that unifies institutional administration, "
        "course delivery, campus wayfinding, transit telemetry, and autonomous AI-powered student self-learning. It provides a comprehensive "
        "overview of the project, details its alignment with core degree modules, establishes the operational background of modern university "
        "campuses, reviews existing educational software, and articulates the rationale behind the selected software development methodology."
    )
    set_para_text(
        doc.paragraphs[210],
        "Higher education ecosystems handle high-density logistical, academic, and administrative operations on a daily basis. A standard "
        "university campus coordinates thousands of undergraduate students, hundreds of faculty members, administrative departments, transport "
        "services, and physical facility inventories. Despite the availability of commercial point solutions, university operations remain heavily "
        "fragmented. Students navigate disconnected portals for grades, fee challans, and class notices; timetables are shared as static PDF documents; "
        "classrooms sit empty while study groups wander corridors; and commuter shuttles encounter urban delays without passenger tracking."
    )
    set_para_text(
        doc.paragraphs[211],
        "Furthermore, student assessment has historically been restricted to periodic formal examinations. Between these milestones, students lack "
        "diagnostic tools for objective self-evaluation. When students consult commercial generative AI chatbots for exam preparation, they face "
        "serious pedagogical risks: hallucinated course guidelines, mathematical proofs with arithmetic errors, uncalibrated difficulty, and a lack "
        "of alignment with prescribed course textbooks. SmartEdu resolves these challenges through an integrated microservices platform featuring a "
        "Universal Campus Gateway and an autonomous Gemini LangGraph self-learning studio."
    )

    # 1.1 Project and Brief
    set_para_text(doc.paragraphs[212], "1.1 Project and Brief (Brief Overview)")
    set_para_text(
        doc.paragraphs[213],
        "SmartEdu is an enterprise-scale web application engineered around twelve microservices and a responsive React 19 / TypeScript single-page "
        "client. Its primary objective is to replace fragmented university portals with a single, cohesive, and intelligent campus ecosystem."
    )
    set_para_text(
        doc.paragraphs[214],
        "The system provides a dual-surface operational model: (1) The Universal Adaptive Campus Gateway, allowing students, visiting scholars, "
        "and faculty to explore public campus telemetry without mandatory login barriers (transit ETAs, room availability, master timetables, "
        "campus directories with live queue counters, and marquee event tournament brackets); and (2) The Authenticated Role-Enforced Workspace, "
        "providing dedicated environments for Students (Academic Cockpit, 8 course sub-cards, AI Self-Learning Studio), Faculty (class attendance marking, "
        "assessment grading, teaching timetables, payroll slips), and Administrators (academic catalog, double-entry fee ledger, payroll runs, audit logs)."
    )
    set_para_text(
        doc.paragraphs[215],
        "The AI Self-Learning Studio empowers students to ingest multi-format study documents (PDF, DOCX, PPTX) into isolated subject vaults protected "
        "by SHA-256 deduplication and a 100MB quota. A cyclical LangGraph workflow coordinates Google Gemini to generate practice tests calibrated across "
        "Bloom's Taxonomy cognitive levels, author step-by-step KaTeX mathematical proofs, visualize topic mastery on an SVG radar chart, and trigger "
        "1-click weakness-focused test regeneration."
    )
    set_para_text(
        doc.paragraphs[216],
        "The backend is developed with Python 3.12 and FastAPI; the frontend with React 19, TypeScript 5.9, Vite 8, and Tailwind CSS 4. Data persistence "
        "is managed by PostgreSQL 16 with pgvector, RabbitMQ 4.1 for event messaging, and Redis 7.4 for idempotency. The system supports multi-container "
        "Docker Compose deployment as well as serverless Python deployment on Vercel backed by Neon PostgreSQL."
    )

    # 1.2 Relevance to Course Modules
    set_para_text(doc.paragraphs[217], "1.2 Relevance to Course Modules")
    modules_text = [
        "Software Engineering: Applying formal software lifecycle models, requirement elicitation, UML modeling, microservices decomposition, architectural boundary verification, and CI/CD quality gates.",
        "Artificial Intelligence & Machine Learning: Implementing Retrieval-Augmented Generation (RAG) using Google Gemini (gemini-2.0-flash and text-embedding-004), pgvector vector indexing, and LangGraph workflow orchestration.",
        "Natural Language Processing: Multi-format document text extraction, syllabus chunking with sliding overlaps, automated topic discovery, and Bloom's Taxonomy cognitive classification.",
        "Database Systems: Designing twelve isolated relational database schemas, enforcing third normal form (3NF), executing Alembic migrations, connection pooling with PgBouncer, and vector indexing using HNSW graphs.",
        "Web Technologies & Frontend: Single-page application development with React 19, TypeScript, Vite, TanStack Query for cache invalidation, React Hook Form, Tailwind CSS 4, and KaTeX mathematical formula rendering.",
        "Information Security: RS256 JWT client tokens, Ed25519 inter-service trust tokens, Argon2id password hashing, SHA-256 cryptographic document deduplication, CORS origin validation, and append-only audit logging.",
        "Distributed Systems: Asynchronous domain event dispatching over RabbitMQ, Redis-backed idempotency keys for at-least-once processing, and RESTful API gateway routing.",
        "Data Structures & Algorithms: Graph algorithms for timetable conflict resolution, cyclical state machine transitions in LangGraph, least-squares grade trajectory regression, and double-entry accounting reconciliation.",
        "Human–Computer Interaction: Cognitive design for educational portals, responsive mobile viewports, WCAG 2.1 AA accessibility, and accessible mathematical typography.",
        "Operating Systems & Cloud Computing: Containerized multi-service orchestration with Docker Compose, Linux signal handling, and serverless execution models."
    ]
    for i, mod in enumerate(modules_text):
        if 218 + i < len(doc.paragraphs):
            set_para_text(doc.paragraphs[218 + i], mod)

    # 1.3 Project Background
    set_para_text(doc.paragraphs[230], "1.3 Project Background")
    set_para_text(
        doc.paragraphs[231],
        "The conceptualization of SmartEdu arose from direct observation of daily operational friction at COMSATS University Islamabad, "
        "Sahiwal Campus. Over multiple semesters, students and faculty consistently encountered recurring coordination challenges: timetable "
        "changes were communicated via physical notice boards or informal WhatsApp groups, classrooms sat empty while study groups searched "
        "for space, and commuter shuttles experienced urban traffic delays without passenger tracking."
    )
    set_para_text(
        doc.paragraphs[232],
        "Simultaneously, traditional LMS platforms functioned merely as static file repositories. Students preparing for midterms and final exams "
        "had no automated mechanisms to evaluate their understanding across cognitive tiers. By consolidating campus operations with an autonomous "
        "curriculum-grounded AI learning studio, SmartEdu provides a scalable model for modern higher education."
    )

    # 1.4 Literature Review & Table 1.1
    set_para_text(doc.paragraphs[235], "1.4 Literature Review")
    set_para_text(
        doc.paragraphs[236],
        "To contextualize SmartEdu, existing enterprise campus management systems (Ellucian Banner, PeopleSoft), open-source LMS platforms "
        "(Moodle, Canvas), commercial classroom apps (Google Classroom), and generative AI chatbots were systematically evaluated across six "
        "core dimensions: operational integration, space telemetry, transit tracking, adaptive assessment, RAG grounding, and architectural resilience."
    )
    # Table 5: Table 1.1 Comparison
    t5_data = [
        ["Evaluation Feature", "Ellucian Banner / PeopleSoft", "Moodle / Canvas LMS", "Google Classroom", "Commercial AI Chatbots", "SmartEdu (Our Platform)"],
        ["System Architecture", "Heavy Monolith", "Monolith / Modular", "Multi-Tenant SaaS", "Cloud Microservice", "12 Microservices / Serverless Gateway"],
        ["Universal Public Gateway", "None (Login Required)", "None (Login Required)", "None (Login Required)", "Generic Web UI", "Open Public Gateway + Role Workspaces"],
        ["Course Cockpit", "Tabular Tables", "Multi-Screen Modules", "Stream & Classwork", "Not Applicable", "High-Density Card + 8 Sub-Cards"],
        ["Attendance Guard", "Static Roll", "Manual Entry", "None", "None", ">= 75% Regulatory Alert + Recovery Calc"],
        ["Dynamic Space Finder", "Basic Facility DB", "None", "None", "None", "Real-Time Block Filters + Telemetry"],
        ["Transit Telemetry", "None", "None", "None", "None", "Stop ETAs + Disruption Bulletins"],
        ["Campus Wayfinding", "None", "None", "None", "None", "6 Directories + Vector Floor Blueprints"],
        ["Marquee Events", "None", "Calendar Feed", "Calendar Feed", "None", "Calendar Morphing + Knockout Brackets"],
        ["Document Ingestion", "None", "Upload Only", "File Attachment", "File Upload (Ephemeral)", "PDF/DOCX/PPTX RAG + Quota Meter"],
        ["Assessment Generator", "None", "Manual Authoring", "Manual Authoring", "Ungrounded Prompts", "LangGraph Bloom's Taxonomy Engine"]
    ]
    update_table(doc.tables[5], t5_data, has_header=True)

    # 1.5 Analysis from Literature Review
    set_para_text(doc.paragraphs[246], "1.5 Analysis from Literature Review")
    set_para_text(
        doc.paragraphs[247],
        "The comparative analysis identifies five fundamental gaps: (1) The Architectural Disconnect between operational telemetry and course delivery; "
        "(2) The Assessment Authoring Burden resting entirely on human instructors; (3) The Ungrounded LLM Risk where commercial chatbots hallucinate "
        "course concepts; (4) The Absence of Cognitive Trajectory Modeling across syllabus topics; and (5) The Enterprise Rigidity of legacy ERP systems."
    )

    # 1.6 Methodology
    set_para_text(doc.paragraphs[253], "1.6 Methodology and Software Lifecycle for This Project")
    set_para_text(
        doc.paragraphs[254],
        "The project followed the Agile Scrum methodology across four macro development phases comprising eighteen structured bi-weekly sprints. "
        "This iterative approach enabled continuous tuning of Gemini RAG vector chunking, LangGraph state graph transitions, and microservice resilience."
    )

    # 1.7 Rationale
    set_para_text(doc.paragraphs[265], "1.7 Rationale Behind Selected Methodology")
    set_para_text(
        doc.paragraphs[266],
        "Agile Scrum was chosen over linear waterfall models because the platform integrates research-oriented AI components (Gemini RAG prompt "
        "engineering, Bloom's cognitive calibration, KaTeX proof generation) with enterprise microservices engineering, requiring iterative validation."
    )

    # =========================================================================
    # 3. CHAPTER 2: PROBLEM DEFINITION
    # =========================================================================
    print("Updating Chapter 2: Problem Definition...")
    set_para_text(doc.paragraphs[270], "Chapter 2")
    set_para_text(doc.paragraphs[271], "Problem Definition")
    set_para_text(doc.paragraphs[273], "2 Problem Definition")

    set_para_text(doc.paragraphs[275], "2.1 Problem Statement")
    set_para_text(
        doc.paragraphs[276],
        "Higher education operations suffer from four core systemic failures: (1) Fragmented academic navigation and cognitive overload across nested LMS screens; "
        "(2) Invisible campus facilities and empty classroom hunting; (3) Commuter shuttle delays without passenger telemetry; and (4) The lack of curriculum-aligned, "
        "diagnostic AI assessment tools that provide mathematically rigorous explanations."
    )

    # 2.2 Deliverables & Table 2.1
    set_para_text(doc.paragraphs[282], "2.2 Deliverables and Development Requirements")
    set_para_text(doc.paragraphs[284], "2.2.1 Deliverables")
    set_para_text(
        doc.paragraphs[285],
        "Project deliverables encompass: (1) Universal Adaptive Campus Gateway; (2) Student Academic Cockpit with 8 sub-cards; (3) Intelligent Timetable Engine; "
        "(4) Dynamic Space Finder; (5) Smart Transit Telemetry; (6) Campus Hub Directory & SVG Blueprints; (7) Marquee Events Portal; (8) AI Self-Learning Studio; "
        "(9) Institutional ERP (Double-entry finance, payroll, maker-checker); and (10) Complete automated test suites."
    )

    set_para_text(doc.paragraphs[295], "2.2.2 Development Requirements")
    set_para_text(doc.paragraphs[297], "2.2.2.1 Technical Development Requirements")
    
    # Table 6: Table 2.1 Tools & Tech
    t6_data = [
        ["Component", "Technology / Tool Used"],
        ["Frontend Framework & Language", "React 19.2, TypeScript 5.9, Vite 8.3"],
        ["Styling & UI Components", "Tailwind CSS 4.3, Lucide React, Radix UI Primitives"],
        ["Frontend State & Data Fetching", "TanStack Query v5, Zustand v5, React Hook Form, Zod"],
        ["Mathematical Typesetting", "KaTeX 0.19.1 (Step-by-Step LaTeX Rendering)"],
        ["Backend Framework & Language", "Python 3.12, FastAPI 0.115, Starlette, Uvicorn"],
        ["Data Validation & ORM", "Pydantic v2.9, SQLAlchemy 2.0, Alembic 1.13"],
        ["AI Orchestration & LLMs", "Google Gemini API (gemini-2.0-flash), LangGraph 0.2, LangChain 0.3"],
        ["Vector Search & Embeddings", "Google text-embedding-004 (768 dimensions), pgvector 0.3.0"],
        ["Document Parsing & Extraction", "pypdf 5.0, pdfplumber 0.11, python-docx 1.1, python-pptx 1.0"],
        ["Relational Database", "PostgreSQL 16 (12 microservice schemas), Neon PgBouncer"],
        ["Message Broker & Cache", "RabbitMQ 4.1 (AMQP), Redis 7.4 (Idempotency & Session Store)"],
        ["Security & Cryptography", "PyJWT (RS256 / Ed25519), Argon2id (pwdlib), Cryptography (Fernet)"],
        ["Testing & Quality Assurance", "Pytest 8.4, Vitest 5.0, Playwright 1.50, Testing Library"],
        ["DevOps & Cloud Deployment", "Docker, Docker Compose, GitHub Actions CI/CD, Vercel Serverless"]
    ]
    update_table(doc.tables[6], t6_data, has_header=True)

    set_para_text(doc.paragraphs[311], "2.3 Current System")
    set_para_text(
        doc.paragraphs[312],
        "Current university workflows rely on static Excel timetables pinned to physical bulletin boards, manual classroom walkthroughs to find empty desks, "
        "unmonitored commuter buses, passive file-repository LMS platforms, and manual fee voucher challans prone to delays and reconciliation errors."
    )

    # =========================================================================
    # 4. CHAPTER 3: REQUIREMENT ANALYSIS
    # =========================================================================
    print("Updating Chapter 3: Requirement Analysis (Tables 3.1 to 3.31)...")
    set_para_text(doc.paragraphs[318], "Chapter 3")
    set_para_text(doc.paragraphs[319], "Requirement Analysis")
    set_para_text(doc.paragraphs[321], "3 Requirement Analysis")
    set_para_text(doc.paragraphs[323], "3.1 Use Case Diagram")
    set_para_text(
        doc.paragraphs[324],
        "Figure 3.1 illustrates the use case diagram across five primary human actors (Student, Faculty Member, Institutional Administrator, "
        "Transit Operator, Platform Security Officer) and two external system actors (Google Gemini API, Simulated 1Link Banking Gateway)."
    )

    set_para_text(doc.paragraphs[335], "3.2 Detailed Use Cases")

    # Tables 7 to 21 (Tables 3.1 to 3.15 Use Cases)
    use_cases = [
        ("UC-01", "User Registration & Role Onboarding", "Student, Faculty, Admin", "Registers institutional users with Argon2id credentials and base roles.", "User navigates to registration page.", "Institutional email domain verified.", "User persisted; verification event emitted.", "1. Submit credentials. 2. Validate format. 3. Hash with Argon2id. 4. Assign role. 5. Emit RabbitMQ event.", "Admin-provisioned onboarding bypasses email verification.", "Duplicate email: HTTP 409 Conflict. Weak password: Form rejects.", "Passwords never stored plaintext. Mandatory academic department."),
        ("UC-02", "Multi-Factor Authentication & Role Login", "Student, Faculty, Admin", "Authenticates credentials and enforces role boundary checks.", "User submits login form.", "User account is active.", "RS256 JWT access token (15m) and refresh cookie issued.", "1. Enter credentials. 2. Rate limit check. 3. Verify hash. 4. Assert role. 5. Issue RS256 token. 6. Redirect to portal.", "Student attempting faculty portal is rejected with role mismatch error.", "Rate limit exceeded: HTTP 429. Mismatch: Generic error.", "Access token expires in 15m. Refresh tokens rotate upon use."),
        ("UC-03", "Ingest Study Materials into Subject Vault", "Student", "Uploads course notes, past papers, and slides into subject vault.", "Student drops file in AI Studio.", "Student authenticated; file size <= 10MB.", "Document chunked, embedded via text-embedding-004, stored in pgvector.", "1. Select PDF/DOCX/PPTX. 2. SHA-256 hash. 3. Quota check (100MB). 4. Extract text. 5. Chunk (500 tokens). 6. Embed. 7. Update topic inventory.", "Duplicate file hash links existing chunks without re-embedding.", "Quota exceeded (>100MB): HTTP 413. Unsupported format: HTTP 415.", "Strict 100MB per student quota. Ingested files isolated by student ID."),
        ("UC-04", "Generate AI Assessment via Bloom's Taxonomy", "Student, Google Gemini", "Synthesizes practice assessment calibrated across cognitive tiers.", "Student clicks Generate Assessment.", "Subject contains at least 1 ingested document.", "Structured JSON test with questions and proof derivations created.", "1. Choose count (5-30), Bloom tier, topics. 2. LangGraph RetrievalNode searches pgvector. 3. DraftQuestionNode prompts Gemini. 4. DistractorAuditorNode validates options. 5. NumericalSolverNode generates LaTeX proofs. 6. QualityGate commits test.", "Omitted topic tags sample evenly across all indexed syllabus units.", "LLM timeout: LangGraph retries x2 then uses template fallback.", "Questions must cite syllabus topics. Quantitative items require proofs."),
        ("UC-05", "Interactive Test Attempt & Timed Submission", "Student", "Student attempts AI test under countdown timer supervision.", "Student clicks Start Test.", "Assessment status is READY.", "Answers recorded, score computed, attempt status becomes EVALUATED.", "1. Display questions with timer. 2. Student selects choices on question grid. 3. Click Submit Test. 4. Server evaluates in constant time. 5. Store score and time. 6. Route to review screen.", "Timer expires: System auto-submits choices immediately.", "Browser disconnect: State persists in local storage and re-syncs.", "Timer enforced client and server-side. Resubmissions blocked."),
        ("UC-06", "Diagnostic Evaluation & Step-by-Step LaTeX Review", "Student", "Presents granular scoring, pedagogical rationale, and math proofs.", "Student completes test attempt.", "Attempt has been evaluated.", "Diagnostic review displayed; review timestamp recorded.", "1. Display score percentage and duration. 2. Contrast selected vs correct keys. 3. Render 'Why is this correct?' rationale. 4. Click 'View Solution' for quantitative questions. 5. Render KaTeX derivations.", "100% score offers immediate Challenge Mode test option.", "KaTeX syntax error: Falls back to raw code span formatting.", "Explanations must cite student's uploaded document concepts."),
        ("UC-07", "Topic Mastery Profiling & Smart Test Regeneration", "Student", "Classifies topic proficiency on SVG radar chart and regenerates weak-focused test.", "Student opens Mastery tab.", "Student completed >= 1 test.", "Mastery scores updated, SVG radar rendered, targeted test drafted.", "1. Aggregate historical scores across topics. 2. Classify into Strong (>=75%), Moderate (50-74%), Weak (<50%). 3. Render SVG Radar Chart. 4. Click 'Smart Regenerate'. 5. Draft test with 70% weak topic allocation.", "Student selects Challenge Mode (100% Hard Bloom items).", "Insufficient data (<1 test): Displays prompt to attempt initial test.", "Mastery uses exponential recency-weighted scoring."),
        ("UC-08", "Query Class Timetable & Export Calendar", "Student, Faculty", "Displays weekly schedules and exports to Google/Apple Calendar.", "User opens Timetable card.", "Timetable published by Scheduling Svc.", "Schedule displayed with room context; .ics downloaded.", "1. Select Student or Teacher mode. 2. If Student: Select section (BCS-7C) to view slots, rooms, capacities. 3. If Teacher: Select faculty name. 4. Compute daily lecture counts. 5. Click Export (.ics). 6. Trigger download.", "Toggle to Interactive Timeline view with moving red current-time marker.", "Section has no slots: Displays empty-state banner.", "Timetable must display room capacities and enrolled student cohort sizes."),
        ("UC-09", "Discover & Reserve Free Classroom Space", "Student, Faculty", "Finds vacant classrooms and places 90-minute study reservation hold.", "User opens Space Finder.", "Facility database active.", "Available rooms listed; reservation created with auto-release timer.", "1. Filter by Day/Slot or click 'Available Right Now'. 2. Select block (A, B, C, D, Labs). 3. View capacities, equipment chips, 'Free Until' indicators. 4. Click 'Reserve'. 5. Assign 90m hold and issue check-in QR.", "Unchecked reservation auto-releases after 15-minute grace period.", "Concurrent reservation: HTTP 409 Conflict if already reserved.", "Reservations capped at 90 minutes. Only enrolled students may hold rooms."),
        ("UC-10", "Inspect Transit Routes & Stop Arrival ETAs", "Student, Faculty, Transit", "Displays city commuter routes, campus shuttles, and live ETAs.", "User opens Transport Service.", "Route telemetries registered.", "Route itineraries, stop ETAs, driver contacts, and alerts shown.", "1. Select City Routes or Intra-Campus Shuttles. 2. Choose route (Farid Town Point). 3. View bus number, driver contact, occupancy status. 4. View stop timeline with scheduled vs actual ETAs. 5. Display active disruption notices.", "Transit operator updates bus coordinates; client updates ETAs in real time.", "Service suspended: High-visibility disruption banner displayed.", "ETA calculations incorporate historical traffic offsets. Verified driver contacts."),
        ("UC-11", "Campus Hub Directory & Office Queue Tracking", "Student, Faculty, Staff", "Centralizes directory, office hours, queue tokens, and blueprints.", "User opens Campus Hub.", "Directory entities active.", "Directory information, live queue status, and floor maps rendered.", "1. Select directory tab (Faculty, Office, Lab, Classroom, Library, Stats). 2. View office counter hours and live token ('Token #42 in Service'). 3. In Labs: View equipment inventory. 4. In Library: View seat meter (78% Occupied). 5. Click 'View Floor Blueprint' for SVG room locator.", "User types search term; directory cards filter dynamically.", "Queue server offline: Displays static office hours with offline chip.", "Offices must display official working hours and contact extensions."),
        ("UC-12", "Sports Gala Fixtures & Elimination Tournament Tracking", "Student, Faculty, Sports Coord", "Tracks marquee events with fixtures, brackets, and standings.", "User opens Sports Week.", "Tournament draws published.", "Live scores, knockout bracket trees, and leaderboard displayed.", "1. System detects calendar mode (Sports Gala in Spring, Tech Gala in Fall). 2. Select day pill (Mon-Fri). 3. View day-grouped fixtures with sport, venue, and live score. 4. View Knockout Brackets tree. 5. View Trophy Standings points table.", "Click 'Subscribe to Alerts' to register push token for department matches.", "Match postponed: Status updates to POSTPONED with delay notes.", "Standings points: Gold = 10 pts, Silver = 5 pts, Bronze = 2 pts."),
        ("UC-13", "Student Fee Invoice Checkout & Installment Payment", "Student, 1Link Gateway", "Manages fee payments, concessions, installments, and checkout.", "Student opens Finance tab.", "Active fee invoice exists.", "Invoice marked PAID, double-entry GL ledger updated, receipt issued.", "1. Review tuition breakdown, concessions (25% Merit), and due dates. 2. Select full payment or installment. 3. Click 'Pay Now' (JazzCash, EasyPaisa, 1Link). 4. Create checkout intent with idempotency key. 5. Banking gateway settles. 6. Record double-entry GL postings. 7. Mark PAID and issue receipt.", "Overdue fee (>10 days past due date) appends flat PKR 500 penalty.", "Payment declined: Invoice remains ISSUED with error message.", "Double-entry invariant sum(Debits) == sum(Credits) mandatory. Maker-checker on refunds."),
        ("UC-14", "Institutional Payroll Run & Maker-Checker Approval", "Admin, HR Officer", "Computes monthly faculty salaries and enforces dual approval.", "HR Officer starts payroll.", "Payroll period open.", "Gross-to-net calculations sealed, dual approval recorded, payslips issued.", "1. Initiate payroll run for month. 2. Gross-to-net engine calculates base, allowances, tax/provident deductions. 3. Status set to PENDING_APPROVAL. 4. Distinct Approver inspects ledger. 5. Approver executes sign-off; status transitions to APPROVED. 6. Dispatch simulated 1Link batch disbursements.", "Approver detects discrepancy: Rejects run with remarks for adjustment.", "Self-approval attempt: HTTP 403 Forbidden (Creator cannot approve own run).", "Segregation of duties is mandatory. Student accounts blocked from payroll."),
        ("UC-15", "Platform Audit Log & System Configuration Inspection", "Platform Admin, Security", "Inspects immutable audit trails, feature flags, and health probes.", "Admin opens Platform tab.", "Admin role verified.", "Audit logs displayed with redacted secrets; health states verified.", "1. Access platform dashboard. 2. View health/readiness probes across all 12 microservices. 3. Inspect security audit log with actor IDs, correlation IDs, and action types. 4. Secrets and credentials automatically redacted. 5. Manage feature flags.", "Admin exports audit trail as structured JSON for compliance archiving.", "Non-admin access: Protected route immediately redirects to /forbidden.", "Audit logs are append-only. Modification or deletion blocked.")
    ]

    for idx, uc in enumerate(use_cases):
        t_obj = doc.tables[7 + idx]
        fields = [
            ["Field", "Description"],
            ["Use case ID", uc[0]],
            ["Use case name", uc[1]],
            ["Actors", uc[2]],
            ["Description", uc[3]],
            ["Trigger", uc[4]],
            ["Pre-condition", uc[5]],
            ["Post-condition", uc[6]],
            ["Normal flow", uc[7]],
            ["Alternative flow", uc[8]],
            ["Exceptions", uc[9]],
            ["Business rules", uc[10]]
        ]
        update_table(t_obj, fields, has_header=True)

    # Tables 22 to 36 (Functional Requirements FR-001 to FR-015)
    set_para_text(doc.paragraphs[367], "3.3 Functional Requirements")
    fr_list = [
        ("FR-001", "Multi-Factor Authentication & Role-Enforced Identity", "The system shall authenticate users via email and Argon2id-hashed credentials, issuing an RS256-signed JWT access token (15-minute lifetime) and a rotating HttpOnly refresh cookie (7-day lifetime), enforcing dedicated role boundaries for students, faculty, and administrators.", "Enterprise Security Standard & HEC Identity Guidelines", "Ensures secure access control and prevents unauthorized cross-role privilege escalation.", "Access tokens must contain user UUID, role array, and permission scopes. Passwords must meet NIST SP 800-63B standards.", "None", "High"),
        ("FR-002", "Multi-Format Document Ingestion & Storage Quota Meter", "The system shall accept syllabus, lecture notes, and past paper uploads in PDF, DOCX, and PPTX formats up to 10 MB per file, enforcing an aggregate 100 MB storage quota per student account.", "Academic Self-Learning Specification (Module 8)", "Students require flexible document ingestion to ground the AI assessment engine in real course materials.", "Uploaded files must be validated via MIME-type signature checks; path traversal characters must be sanitized.", "FR-001", "High"),
        ("FR-003", "Asynchronous Document Extraction & SHA-256 Deduplication", "The system shall compute a SHA-256 cryptographic checksum for every uploaded document to prevent duplicate chunking, extracting text via pypdf, python-docx, and python-pptx within asynchronous background worker tasks.", "System Performance & Storage Optimization Requirement", "Prevents redundant vector storage overhead and maintains snappy frontend responsiveness during ingestion.", "If an identical SHA-256 hash exists for the student, existing document chunks must be linked immediately.", "FR-002", "High"),
        ("FR-004", "Semantic Vector Embedding & pgvector Storage", "The system shall chunk extracted text into 500-token units with 50-token overlaps, generate 768-dimensional dense vector embeddings via Google text-embedding-004, and persist chunks in PostgreSQL using the pgvector extension.", "AI Architecture Specification", "Provides high-precision semantic retrieval of relevant textbook and slide passages during assessment drafting.", "Vector searches must partition strictly by student_id to prevent cross-tenant data leakage.", "FR-003", "High"),
        ("FR-005", "LangGraph Bloom's Taxonomy Assessment Generator", "The system shall implement a multi-node cyclical LangGraph workflow orchestrating Google Gemini (gemini-2.0-flash) to generate 5 to 30 multiple-choice questions calibrated across Bloom's Taxonomy levels (Recall, Application, Synthesis).", "Pedagogical Assessment Standard", "Ensures practice tests evaluate deep analytical problem-solving rather than rote memorization alone.", "Every generated question must specify a target topic, cognitive level, plausible distractors, and an answer key.", "FR-004", "High"),
        ("FR-006", "Quantitative Step-by-Step LaTeX Derivation Solver", "The system shall detect quantitative, mathematical, or algorithmic questions during generation and author exhaustive, step-by-step LaTeX derivations renderable via KaTeX on the client review interface.", "STEM Course Pedagogy Requirement", "Students studying computer science, engineering, and mathematics require explicit mathematical derivations to understand mistakes.", "Mathematical formulas must be enclosed in valid KaTeX delimiters ($...$ or $$...$$).", "FR-005", "High"),
        ("FR-007", "Instant Diagnostic Grading & Document-Cited Rationale", "The system shall evaluate submitted assessment attempts in constant time, compute aggregate percentage scores, and display pedagogical explanations that cite specific concepts from the student's ingested documents.", "Diagnostic Evaluation Requirement", "Provides immediate formative feedback, eliminating the multi-week delay of traditional manual grading.", "Scoring logic must execute deterministically on the server; client-supplied scores must never be trusted.", "FR-005", "High"),
        ("FR-008", "Cognitive Topic Mastery Profiling & SVG Radar Visualization", "The system shall calculate running student proficiency scores across syllabus topics, classify mastery into Strong (>= 75%), Moderate (50-74%), and Weak (< 50%), and render an interactive multi-axis SVG radar chart.", "Student Mastery Analytics Specification", "Visualizes knowledge gaps intuitively, allowing students to target study time efficiently.", "Topic mastery must incorporate exponential decay to favor performance in recent attempts over older ones.", "FR-007", "High"),
        ("FR-009", "1-Click Adaptive Weakness-Remediating Test Regeneration", "The system shall provide an automated 'Smart Regenerate' capability that inspects historical topic weaknesses and dynamically allocates 70% of new assessment questions to weak topics and 30% to reinforcement topics.", "Adaptive Learning Engine Specification", "Closes learning loops automatically by actively challenging students on concepts they previously failed.", "Smart regeneration must support three modes: Weakness-Remediation, Balanced Review, and Challenge Mode.", "FR-008", "High"),
        ("FR-010", "Universal Public Campus Gateway & Direct Module Navigation", "The system shall expose a credential-free public gateway at / and /explore rendering eight distinct operational module cards, enabling instant exploration of public campus schedules, transit, directory, and facility data.", "Client Usability Specification (Module 1)", "Eliminates login friction for everyday campus inquiries while securing private academic records behind auth guards.", "Public gateway routes must never expose confidential student identities, grades, or financial ledgers.", "None", "High"),
        ("FR-011", "Dual-Perspective Timetable Engine & Calendar Export", "The system shall display weekly academic timetables filtered by Student Section (with capacity and lecture counts) and Teacher Name, providing 1-click .ics calendar export for Google, Apple, and Outlook calendars.", "Schedule Engine Specification (Module 3)", "Provides responsive schedule parsing on mobile devices and eliminates reliance on static PDF tables.", "Generated .ics files must conform to RFC 5545 specifications with valid UID, DTSTART, and DTEND properties.", "None", "High"),
        ("FR-012", "Dynamic Space Telemetry & 90-Minute Study Reservation Hold", "The system shall query vacant classrooms across Block A, Block B, Block C, Block D, and Engineering Labs, displaying student capacities, equipment chips, and 'Free Until' indicators, allowing authorized students to hold rooms for 90 minutes.", "Space Finder Specification (Module 4)", "Optimizes physical campus asset utilization and eliminates corridor wandering during study hours.", "Unchecked room reservations must automatically release after a 15-minute grace period.", "FR-001", "Medium"),
        ("FR-013", "Smart Transit Fleet Telemetry & Emergency Bulletins", "The system shall render stop-by-stop itineraries for city commuter routes and intra-campus shuttles with scheduled vs. estimated actual arrival times (ETAs), vehicle numbers, driver contacts, and active disruption banners.", "Transit Telemetry Specification (Module 5)", "Protects commuter students from missing buses or waiting at remote stops during urban traffic delays.", "Emergency disruption notices must display high-visibility alert styling with administrative verification flags.", "None", "Medium"),
        ("FR-014", "Double-Entry General Ledger, Invoicing & Installment Billing", "The system shall record all financial transactions (billings, concessions, payments, refunds) in an immutable double-entry general ledger enforcing the invariant sum(Debits) == sum(Credits), supporting multi-part installment plans and maker-checker dual approval on refunds.", "Institutional Finance Specification", "Guarantees audit compliance, eliminates accounting discrepancies, and prevents fraudulent unauthorized self-refunds.", "A user who drafts a refund request cannot approve it. Ledger journal entries are strictly append-only.", "FR-001", "High"),
        ("FR-015", "Cryptographic Audit Logging & Platform Observability", "The system shall record all security-critical actions, logins, role modifications, and financial transitions in an append-only audit log with correlation IDs, automatic credential redaction, and microservice health observability.", "Enterprise Security & Compliance Standard", "Provides non-repudiation and forensic auditability for institutional compliance.", "Audit records must never contain plain-text passwords, tokens, or confidential exam question keys.", "FR-001", "High")
    ]

    for idx, fr in enumerate(fr_list):
        t_obj = doc.tables[22 + idx]
        fields = [
            ["Field", "Description"],
            ["Identifier", fr[0]],
            ["Title", fr[1]],
            ["Requirement", fr[2]],
            ["Source", fr[3]],
            ["Rationale", fr[4]],
            ["Business rule", fr[5]],
            ["Dependencies", fr[6]],
            ["Priority", fr[7]]
        ]
        update_table(t_obj, fields, has_header=True)

    # Table 37: Table 3.31 Summary of Non-Functional Requirements
    set_para_text(doc.paragraphs[399], "3.4 Non-Functional Requirements")
    t37_data = [
        ["ID", "Category", "Measurable Target", "Verification Method"],
        ["NFR-001", "Performance", "API response <= 200 ms; Vector search <= 150 ms", "Automated HTTP benchmarks & Locust load tests"],
        ["NFR-002", "Scalability", "Support 500 concurrent sessions without lock contention", "Concurrent PgBouncer connection tests"],
        ["NFR-003", "Security", "Argon2id hashing; RS256 / Ed25519 cryptographic tokens", "Security unit test suite (test_security.py)"],
        ["NFR-004", "Privacy", "Strict multi-tenant isolation by student_id", "Automated tenant boundary isolation tests"],
        ["NFR-005", "Reliability", "Zero duplicate financial postings on network retry", "Redis idempotency verification tests"],
        ["NFR-006", "AI Grounding", "100% of generated questions cite extracted topics", "Pydantic JSON schema gatekeeper assertion"],
        ["NFR-007", "Usability", "WCAG 2.1 Level AA compliance; Full mobile responsiveness", "Playwright automated cross-viewport journeys"],
        ["NFR-008", "Portability", "1-Click execution via Docker Compose & Vercel serverless", "Clean container deployment validation script"]
    ]
    update_table(doc.tables[37], t37_data, has_header=True)

    # =========================================================================
    # 5. CHAPTER 4: DESIGN AND ARCHITECTURE
    # =========================================================================
    print("Updating Chapter 4: Design and Architecture...")
    set_para_text(doc.paragraphs[419], "Chapter 4")
    set_para_text(doc.paragraphs[420], "Design and Architecture")
    set_para_text(doc.paragraphs[422], "4 Design and Architecture")
    set_para_text(doc.paragraphs[424], "4.1 System Architecture")
    set_para_text(
        doc.paragraphs[425],
        "SmartEdu is architected as an enterprise distributed system combining decoupled, domain-driven microservices for core institutional "
        "operations with a unified serverless API Gateway and an asynchronous LangGraph AI pipeline. Figure 4.1 illustrates the six-tier architecture: "
        "Client Presentation Layer, Edge & Security Middleware, API Gateway, Domain Microservices, AI Assessment Engine, and Persistent Data & Messaging."
    )

    set_para_text(doc.paragraphs[428], "4.1.1 Client Layer (Frontend Interface)")
    set_para_text(doc.paragraphs[429], "Built with React 19, TypeScript 5.9, and Vite 8, the SPA provides zero-latency rendering with TanStack Query caching and client-side KaTeX mathematical formula rendering.")
    
    set_para_text(doc.paragraphs[430], "4.1.2 Edge and Security Middleware Layer")
    set_para_text(doc.paragraphs[431], "Validates CORS origin headers, checks sliding-window rate limits, verifies RS256 JWT tokens, and enforces Redis-backed idempotency keys on mutating financial requests.")
    
    set_para_text(doc.paragraphs[432], "4.1.3 Application Layer (Microservices & Serverless Gateway)")
    set_para_text(doc.paragraphs[433], "Business logic is encapsulated across twelve domain microservices in FastAPI. On Vercel, api/index.py mounts all routers with in-process zero-network JWKS mock interception.")

    set_para_text(doc.paragraphs[434], "4.1.4 AI and Autonomous Learning Layer")
    set_para_text(doc.paragraphs[435], "The Learning Service incorporates a cyclical LangGraph state graph governing Google Gemini (gemini-2.0-flash and text-embedding-004), distractor auditing, and LaTeX solvers.")

    set_para_text(doc.paragraphs[436], "4.1.5 Data Layer (Databases and Storage)")
    set_para_text(doc.paragraphs[437], "Twelve independent schemas in PostgreSQL 16 guarantee database isolation. Chunks are indexed with pgvector; RabbitMQ manages domain events; Redis manages idempotency.")

    set_para_text(doc.paragraphs[438], "4.1.6 Integration Layer (External Services)")
    set_para_text(doc.paragraphs[439], "Integrates with Google Gemini API for LLM generation, simulated 1Link banking adapters for fee settlement and payroll, and SMTP services for notifications.")

    set_para_text(doc.paragraphs[440], "4.1.7 Communication Flow")
    set_para_text(doc.paragraphs[441], "Requests carry Authorization: Bearer <JWT> headers. Gateway asserts claims, services execute transactions, emit RabbitMQ events, and return typed Pydantic responses.")

    set_para_text(doc.paragraphs[442], "4.2 Process Flow")
    set_para_text(doc.paragraphs[443], "Figure 4.2 illustrates the end-to-end process flow: Multi-format document ingestion (PDF, DOCX, PPTX), SHA-256 deduplication, 500-token chunking, pgvector indexing, LangGraph test generation, timed testing, auto-grading, and SVG mastery radar updating.")

    # 4.3 System Modules
    set_para_text(doc.paragraphs[447], "4.3 System Modules")
    set_para_text(doc.paragraphs[449], "4.3.1 Universal Adaptive Gateway & Main Dashboard Module")
    set_para_text(doc.paragraphs[451], "4.3.2 Student Academic Cockpit & Course Command Center Module")
    set_para_text(doc.paragraphs[453], "4.3.3 Intelligent Timetable & Schedule Engine Module")
    set_para_text(doc.paragraphs[455], "4.3.4 Dynamic Space Finder & Free Slot Navigator Module")
    set_para_text(doc.paragraphs[457], "4.3.5 Smart Transit & Fleet Telemetry Module")
    set_para_text(doc.paragraphs[459], "4.3.6 Campus Hub, Directory & Spatial Wayfinding Module")
    set_para_text(doc.paragraphs[461], "4.3.7 Campus Life, Marquee Events & Sports Gala Portal Module")
    set_para_text(doc.paragraphs[463], "4.3.8 AI Self-Learning & Adaptive Assessment Studio Module")
    set_para_text(doc.paragraphs[468], "4.3.9 Identity, Authentication & Role Governance Module")
    set_para_text(doc.paragraphs[470], "4.3.10 Institutional Finance & General Ledger Module")
    set_para_text(doc.paragraphs[472], "4.3.11 Automated Payroll & Compensation Module")
    set_para_text(doc.paragraphs[474], "4.3.12 Platform Operations, Security & Audit Logging Module")

    set_para_text(doc.paragraphs[476], "4.4 Design Models")
    set_para_text(doc.paragraphs[478], "4.4.1 Sequence Diagram")
    set_para_text(doc.paragraphs[479], "Figure 4.4 illustrates the end-to-end Sequence Diagram of Student test generation, attempt execution, constant-time grading, and diagnostic review.")

    set_para_text(doc.paragraphs[483], "4.4.2 Class Diagram")
    set_para_text(doc.paragraphs[484], "Figure 4.5 illustrates the Core Educational & Assessment Domain Class Diagram spanning Student, CourseOffering, SubjectVault, StudyMaterial, DocumentChunk, Assessment, QuestionItem, and TimetableSlot.")

    # =========================================================================
    # 6. CHAPTER 5: IMPLEMENTATION
    # =========================================================================
    print("Updating Chapter 5: Implementation (Algorithms 5.1.1 to 5.1.8 & Table 5.1)...")
    set_para_text(doc.paragraphs[489], "Chapter 5")
    set_para_text(doc.paragraphs[490], "Implementation")
    set_para_text(doc.paragraphs[492], "5 Implementation")
    set_para_text(doc.paragraphs[494], "5.1 Algorithms")

    algos = [
        ("5.1.1 Multi-Tenant Role-Enforced Login Algorithm", "Function: AuthenticateAndEnforceRole(email, password, targetPortalRole, clientIP)", "Input: email (string), password (string), targetPortalRole (string), clientIP (string)\nOutput: JWT access token and session cookie, or rejection error", "1. Apply sliding-window rate limit on (clientIP, email); reject if > 5 attempts in 60s.\n2. Query User record by email; if absent, execute dummy constant-time hash comparison.\n3. Verify password against stored Argon2id hash; on mismatch, log security audit failure.\n4. Check User.roles: if targetPortalRole specified and missing, reject with HTTP 403.\n5. Mint RS256 JWT access token with sub, roles, permissions, iss, aud, exp (15 min).\n6. Generate rotating refresh token and store SHA-256 hash in database (7-day expiry).\n7. Set HttpOnly, Secure, SameSite=Lax cookie and record login audit event.\n8. Return HTTP 200 with access token and user metadata profile."),
        ("5.1.2 Multi-Format Document Ingestion & Deduplication Algorithm", "Function: IngestAndIndexDocument(studentId, subjectId, fileBytes, fileName)", "Input: studentId (UUID), subjectId (UUID), fileBytes (binary), fileName (string)\nOutput: Document ingestion summary with extracted topic units", "1. Validate extension and MIME magic bytes (.pdf, .docx, .pptx); reject others (HTTP 415).\n2. Calculate aggregate storage for studentId; reject if > 100MB quota (HTTP 413).\n3. Compute fileHash = SHA-256(fileBytes); check if duplicate exists for studentId.\n4. If duplicate found, link existing chunks immediately without re-embedding.\n5. Extract text: pypdf for PDF, python-docx for DOCX, python-pptx for PPTX.\n6. Split text into semantic chunks of 500 tokens with 50-token sliding overlaps.\n7. Generate 768-dimensional embeddings via Google text-embedding-004.\n8. Insert into PostgreSQL learning_document_chunks using pgvector index.\n9. Extract syllabus topic units via Gemini and update SubjectVault topic registry."),
        ("5.1.3 LangGraph Bloom's Taxonomy Test Generation Algorithm", "Function: GenerateBloomsTaxonomyAssessment(subjectId, questionCount, bloomTier, topicFilters)", "Input: subjectId (UUID), questionCount (int), bloomTier (string), topicFilters (list)\nOutput: Validated assessment JSON conforming to Pydantic schema", "1. Initialize LangGraph StateGraph (topics, contextChunks, rawQuestions, validatedQuestions).\n2. Execute RetrievalNode: embed query and retrieve top-10 chunks via pgvector cosine distance.\n3. Execute DraftQuestionNode: prompt Gemini 2.0 Flash with Bloom's Taxonomy schema.\n4. Execute DistractorAuditorNode: assert distractors are mutually exclusive and plausible.\n5. Execute NumericalSolverNode: detect quantitative items and author step-by-step LaTeX proofs.\n6. Execute QualityGateNode: validate JSON against Pydantic TestSchema; retry draft on failure.\n7. Commit validated Assessment to database with status READY and return payload."),
        ("5.1.4 Step-by-Step LaTeX Numerical Proof & Audit Algorithm", "Function: AuthorAndAuditNumericalProofs(questionPrompt, correctOption, documentContext)", "Input: questionPrompt (string), correctOption (string), documentContext (string)\nOutput: Validated KaTeX-compliant step-by-step mathematical derivation string", "1. Identify mathematical variables, units, equations, and constants in prompt.\n2. Formulate step-by-step prompt requiring initial equation, substitution, and boxed answer.\n3. Invoke Google Gemini API with temperature = 0.1 to enforce deterministic arithmetic.\n4. Receive raw derivation text; validate delimiter balance (count of $ must equal closing $).\n5. Scan regex for unsupported KaTeX macros (e.g. \\DeclareMathOperator -> \\operatorname).\n6. Verify that step-by-step derivation arrives at the declared correct option.\n7. Return sanitized KaTeX proof string."),
        ("5.1.5 Topic Mastery Profiling & Cognitive Radar Algorithm", "Function: ComputeTopicMasteryRadar(studentId, subjectId)", "Input: studentId (UUID), subjectId (UUID)\nOutput: List of topic mastery records with radial coordinates for SVG rendering", "1. Query all completed AssessmentAttempt records for studentId under subjectId.\n2. Aggregate student answers by topic tag along with attempt timestamps.\n3. Apply recency-weighted exponential smoothing: weight = exp(-0.05 * ageDays).\n4. Compute mastery %: classify into Strong (>=75%), Moderate (50-74%), Weak (<50%).\n5. Calculate radial polygon vertices: r = (mastery % / 100) * maxRadius; compute (x, y).\n6. Generate SVG polygon coordinates string.\n7. Return topic classifications, mastery percentages, and SVG coordinate points."),
        ("5.1.6 Adaptive Weakness-Remediating Test Regeneration Algorithm", "Function: RegenerateWeaknessTargetedTest(studentId, subjectId, requestedQuestionCount)", "Input: studentId (UUID), subjectId (UUID), requestedQuestionCount (int)\nOutput: Provisioned adaptive assessment targeting identified knowledge gaps", "1. Execute ComputeTopicMasteryRadar(studentId, subjectId).\n2. Partition topics into weakTopics (<50%) and reinforcementTopics (>=50%).\n3. If weakTopics is empty, trigger Challenge Mode (100% Hard Bloom items).\n4. Compute quota allocation: weakCount = round(0.70 * N); reinforcementCount = N - weakCount.\n5. Fetch document chunks tagged with weakTopics.\n6. Formulate LangGraph prompt focusing 70% of analytical items on weak topics.\n7. Generate, validate, and return adaptive assessment."),
        ("5.1.7 Double-Entry General Ledger Balance & Installment Algorithm", "Function: PostDoubleEntryFeeTransaction(invoiceId, studentId, paymentAmount, channel)", "Input: invoiceId (UUID), studentId (UUID), paymentAmount (Decimal), channel (string)\nOutput: Receipt record and updated ledger balances", "1. Acquire transaction lock on invoice; verify status is not already PAID.\n2. If current date exceeds due date + 10-day grace period, append flat PKR 500 penalty.\n3. Inside atomic transaction: create journal header; add Debit: Cash, Credit: Accounts_Receivable.\n4. Assert accounting invariant: sum(Debits) == sum(Credits); reject unbalanced entries.\n5. Update invoice paidAmount; if paidAmount >= totalAmount set status to PAID.\n6. Record transaction hash and emit finance.invoice.paid.v1 event to RabbitMQ.\n7. Return digital electronic receipt."),
        ("5.1.8 Real-Time Transit Arrival (ETA) Calculation Algorithm", "Function: CalculateStopArrivalETAs(routeId, currentBusCoordinates, currentSpeed)", "Input: routeId (string), currentBusCoordinates (lat, lon), currentSpeed (km/h)\nOutput: Ordered list of route stops with scheduled vs estimated arrival times", "1. Load ordered stops for routeId; identify current segment between Stop_K and Stop_K+1.\n2. For each upcoming stop: calculate road distance from current bus coordinates.\n3. Calculate effectiveSpeed: if currentSpeed > 5, blend (0.7 * speed + 0.3 * historical).\n4. Compute travelTime = (distance / effectiveSpeed) * 60 + (2 min dwell * intermediateStops).\n5. Set calculatedETA = currentTime + travelTime; compute delayMinutes = ETA - scheduledTime.\n6. Check for active disruption bulletins matching routeId; attach alert banner if active.\n7. Return formatted stop itinerary.")
    ]

    p_idx_algo = [496, 511, 526, 540, 555, 566, 581, 593]
    for i, a in enumerate(algos):
        base_p = p_idx_algo[i]
        set_para_text(doc.paragraphs[base_p], a[0])
        set_para_text(doc.paragraphs[base_p + 1], a[1], bold=True)
        set_para_text(doc.paragraphs[base_p + 2], a[2], italic=True)
        set_para_text(doc.paragraphs[base_p + 3], a[3])

    # 5.2 External APIs & Table 38 (Table 5.1)
    set_para_text(doc.paragraphs[605], "5.2 External APIs and Libraries")
    set_para_text(doc.paragraphs[607], "5.2.1 Google Gemini API & text-embedding-004")
    set_para_text(doc.paragraphs[609], "5.2.2 LangGraph & LangChain StateGraph")
    set_para_text(doc.paragraphs[611], "5.2.3 pgvector & PostgreSQL 16")
    set_para_text(doc.paragraphs[613], "5.2.4 Document Extractors (pypdf, python-docx, python-pptx)")
    set_para_text(doc.paragraphs[615], "5.2.5 KaTeX & Mathematical Rendering")
    set_para_text(doc.paragraphs[617], "5.2.6 FastAPI, Pydantic v2 & SQLAlchemy 2.0")
    set_para_text(doc.paragraphs[619], "5.2.7 PyJWT, Cryptography & Password Hashing")
    set_para_text(doc.paragraphs[621], "5.2.8 React 19, TypeScript & Vite")
    set_para_text(doc.paragraphs[623], "5.2.9 Tailwind CSS & Lucide React")
    set_para_text(doc.paragraphs[625], "5.2.10 TanStack Query & React Hook Form")

    # Table 38: Table 5.1 External APIs
    t38_data = [
        ["API / Library", "Purpose in SmartEdu", "Runs"],
        ["Google Gemini API (gemini-2.0-flash)", "Structured Bloom's Taxonomy test drafting & proof solving", "External Cloud API"],
        ["Google Embeddings (text-embedding-004)", "768-dimensional dense vector generation for RAG", "External Cloud API"],
        ["LangGraph 0.2 & LangChain 0.3", "StateGraph orchestration, distractor audit, and schema gates", "Locally in Service (:8007)"],
        ["pgvector 0.3.0", "In-database cosine similarity vector index", "PostgreSQL Server"],
        ["pypdf 5.0 & pdfplumber 0.11", "Multi-column PDF textbook and past paper text extraction", "Locally in Service (:8007)"],
        ["python-docx 1.1 & python-pptx 1.0", "Word document and PowerPoint slide deck extraction", "Locally in Service (:8007)"],
        ["KaTeX 0.19.1", "Real-time browser rendering of step-by-step LaTeX formulas", "Client Browser"],
        ["FastAPI 0.115 & Pydantic v2.9", "Asynchronous REST routing, request parsing, and OpenAPI specs", "Backend Services"],
        ["SQLAlchemy 2.0 & Alembic 1.13", "Database ORM modeling, transactions, and automated migrations", "Backend Services"],
        ["PyJWT 2.9 & pwdlib [argon2]", "RS256 token verification, Ed25519 minting, and Argon2id hashing", "Identity Service (:8001)"],
        ["React 19.2 & TypeScript 5.9", "Reactive component tree, typed hooks, and Single Page App", "Client Browser"]
    ]
    update_table(doc.tables[38], t38_data, has_header=True)

    # 5.3 User Interface
    set_para_text(doc.paragraphs[628], "5.3 User Interface")
    set_para_text(
        doc.paragraphs[629],
        "The SmartEdu user interface employs clean visual hierarchy, high information density, subtle border accents, responsive layouts, "
        "and native support for light and dark themes. Figures 5.1 through 5.12 document the twelve primary operational interfaces."
    )

    # =========================================================================
    # 7. CHAPTER 6: TESTING AND EVALUATION
    # =========================================================================
    print("Updating Chapter 6: Testing and Evaluation (Tables 43 to 48)...")
    set_para_text(doc.paragraphs[663], "Chapter 6")
    set_para_text(doc.paragraphs[664], "Testing and Evaluation")
    set_para_text(doc.paragraphs[666], "6 Testing and Evaluation")

    set_para_text(
        doc.paragraphs[667],
        "SmartEdu was tested comprehensively across all architectural boundaries, from single algorithmic functions and microservice database "
        "transactions to distributed event messaging and multi-role end-to-end browser journeys. All 1,864 backend test cases, 41 frontend unit "
        "and contract test suites, and Playwright browser journeys pass with a 100% success rate."
    )

    # Table 43: Table 6.1 System Testing
    set_para_text(doc.paragraphs[671], "6.1.1 System Testing")
    t43_data = [
        ["Test ID", "Scenario", "Steps", "Expected Result", "Actual Result", "Status"],
        ["ST-01", "Complete Student Journey", "Register account, sign into /login/student, inspect attendance warnings, upload course slide PDF, generate 10-question AI test, submit attempt, inspect KaTeX proofs.", "Registration succeeds, PDF text chunks into pgvector, Gemini drafts 10 questions, test grades instantly, KaTeX derivations render cleanly.", "All steps completed; score and topic radar update cleanly.", "Pass"],
        ["ST-02", "Faculty Timetable & Attendance", "Log into /login/faculty, view teaching timetable for Dr. Munir Ahmad, verify room C-204 allocation, and execute bulk attendance marking.", "Timetable lists assigned slots; attendance session opens and records PRESENT/ABSENT states in database.", "Timetable and attendance persist; records lock upon finalize.", "Pass"],
        ["ST-03", "Dynamic Space Reservation", "Open Space Finder, filter by 'Available Right Now' in Block C, locate Room C-204, and click 'Reserve for Study Group'.", "Room card shows capacity (45 students), equipment tags, and holds 90-minute reservation with QR check-in token.", "Reservation created; auto-release timer active.", "Pass"],
        ["ST-04", "Transit Fleet & Disruption Check", "Open Transport Service, inspect Farid Town Point morning route, verify stop arrival times, and check emergency disruption alert.", "Timetable lists stop-by-stop ETAs, bus driver contact, and displays high-visibility route diversion banner.", "Route timeline and emergency bulletin match backend data.", "Pass"],
        ["ST-05", "Finance Ledger & Maker-Checker", "Generate semester invoice with 25% Merit Scholarship, execute checkout settlement via 1Link adapter, and test refund dual-control guard.", "Double-entry postings balance (sum(D) == sum(C)); invoice marks PAID; student attempting self-refund receives HTTP 403 Forbidden.", "Accounting invariant verified; maker-checker blocks self-approval.", "Pass"],
        ["ST-06", "Universal Gateway Responsive Test", "Access public gateway /explore on mobile browser viewport (375px width), test theme toggle, and navigate to Campus Hub.", "All 8 module cards stack responsively; theme switches between light and dark; directory search operates smoothly.", "Zero horizontal scroll overflow; layout adapts cleanly.", "Pass"]
    ]
    update_table(doc.tables[43], t43_data, has_header=True)

    # Table 44: Table 6.2 Unit Testing
    set_para_text(doc.paragraphs[679], "6.1.2 Unit Testing")
    t44_data = [
        ["No.", "Test case/Test Script", "Attribute and value", "Expected Results", "Result"],
        ["1", "test_argon2id_password_hashing", "pwd='StudentSecure2026!', m=65536, t=3, p=4", "Produces valid Argon2id hash; verifies in constant time; rejects mismatched passwords", "Pass"],
        ["2", "test_double_entry_balance_invariant", "Credits: [Tuition: 45000], Debits: [Cash: 33750, Scholarship: 11250]", "sum(Debits) == sum(Credits); ledger invariant holds; rejects unbalanced entries", "Pass"],
        ["3", "test_latex_proof_delimiter_sanitization", "Raw text with mismatched $$ delimiters and \\DeclareMathOperator", "Sanitizer balances delimiters and replaces unsupported macros with KaTeX-compatible tokens", "Pass"],
        ["4", "test_recency_weighted_topic_mastery", "Historical attempts: [100% (30d ago), 40% (2d ago)]", "Exponential decay penalizes older scores; classifies topic as WEAK (<50%)", "Pass"],
        ["5", "test_sha256_document_deduplication", "Binary stream of 4MB syllabus PDF", "Produces identical 64-char hex digest; suppresses redundant vector chunking", "Pass"]
    ]
    update_table(doc.tables[44], t44_data, has_header=True)

    # Table 45: Table 6.3 Functional Testing
    set_para_text(doc.paragraphs[684], "6.1.3 Functional Testing")
    t45_data = [
        ["No.", "Test case/Test Script", "Attribute and value", "Expected Results", "Result"],
        ["1", "Role-Enforced Student Login", "Student credentials on /login/student", "Access granted to /app/student; access to /app/admin blocked with HTTP 403", "Pass"],
        ["2", "100MB Storage Quota Meter", "Upload file under 100MB", "Upload succeeds; file exceeding 100MB rejected with HTTP 413", "Pass"],
        ["3", "Document Vector Indexing", "Ingest syllabus PDF via Gemini", "768-dimensional vectors stored in pgvector partitioned by student_id", "Pass"],
        ["4", "Bloom's Taxonomy Test Generation", "Question count = 10, Tier = Application", "LangGraph outputs structured JSON assessment conforming to Pydantic schema", "Pass"],
        ["5", "KaTeX Mathematical Derivations", "Quantitative algorithmic question", "Step-by-step LaTeX proof generated and rendered cleanly in browser", "Pass"],
        ["6", "Instant Server-Side Evaluation", "Submit test attempt", "Graded deterministically in constant time; explanations cite source concepts", "Pass"],
        ["7", "SVG Topic Radar Generation", "View Mastery & Analytics tab", "Mastery aggregates populate multi-axis SVG radar polygon in Strong/Moderate/Weak tiers", "Pass"],
        ["8", "Weakness-Targeted Regeneration", "Click Smart Regenerate", "Generates fresh test with 70% of questions allocated to weak topics", "Pass"],
        ["9", "Timetable .ics Calendar Sync", "Click Export to Calendar", "Generates RFC 5545 .ics file with valid VEVENT blocks for Google/Apple Calendar", "Pass"],
        ["10", "Double-Entry Financial Invoicing", "Pay semester tuition installment", "Updates ledger accounts (Debit Cash, Credit AR); maker-checker blocks self-refund", "Pass"],
        ["11", "Dynamic Room Reservation Hold", "Reserve vacant Room C-204 for 90m", "90-minute hold placed with QR token; auto-releases after 15m without check-in", "Pass"]
    ]
    update_table(doc.tables[45], t45_data, has_header=True)

    # Table 46: Table 6.4 Integration Testing
    set_para_text(doc.paragraphs[688], "6.1.4 Integration Testing")
    t46_data = [
        ["No.", "Test case/Test Script", "Attribute and value", "Expected Results", "Result"],
        ["1", "test_student_enrollment_fee_event", "Academic Svc (:8002) & Finance Svc (:8011)", "Emitting academic.enrollment.created.v1 over RabbitMQ provisions student fee ledger", "Pass"],
        ["2", "test_cross_tenant_isolation_boundary", "Learning Svc (:8007) & PostgreSQL pgvector", "Student A querying vector embeddings of Student B receives empty set; leakage blocked", "Pass"],
        ["3", "test_in_process_jwks_dispatch_mock", "API Gateway (api/index.py) & Routers", "Serverless zero-network JWKS mock interceptor resolves public keys in-process", "Pass"],
        ["4", "test_redis_idempotency_checkout_replay", "Finance Svc & Redis 7.4", "Replaying checkout request with duplicate Idempotency-Key returns cached response", "Pass"],
        ["5", "test_phase4_e2e_isolation_suite", "Learning Svc, Gemini API & Database", "Full lifecycle: Subject CRUD, ingestion, quota guard, test generation, and grading pass", "Pass"]
    ]
    update_table(doc.tables[46], t46_data, has_header=True)

    # 6.2 Automated Testing & Tables 47, 48
    set_para_text(doc.paragraphs[692], "6.2 Automated Testing")
    t47_data = [
        ["Tool Name", "Tool Description", "Applied on [list of related test cases / FR / NFR]", "Results"],
        ["Pytest 8.4 & Hypothesis", "Backend unit, property-based, and security tests", "services/* & tests/*; FR-001, FR-005, FR-014, NFR-003", "1,864 tests passing (100% pass rate)"],
        ["Vitest 5.0 & Testing Library", "Frontend React 19 components, hooks, and contracts", "apps/frontend/src; FR-006, FR-008, FR-011", "41 tests passing across 15 suites"],
        ["TypeScript Compiler (tsc)", "Frontend static type checking and contract assertion", "apps/frontend/src; NFR-005", "0 Errors (tsc -b clean compilation)"],
        ["Vite Production Bundler", "Asset tree-shaking, chunking, and syntax checks", "apps/frontend; NFR-001", "Clean build in 740ms (0 errors)"],
        ["Playwright Test Runner", "Multi-role headless browser E2E journeys", "tests/e2e; FR-002, FR-010, FR-013, NFR-007", "All user journeys passing across viewports"]
    ]
    update_table(doc.tables[47], t47_data, has_header=True)

    t48_data = [
        ["No.", "Test case/Test Script", "Attribute and value", "Expected Results", "Result"],
        ["1", "student-api-contract.test.ts", "Student API client schema", "Verifies API schema normalization and typed responses", "Pass"],
        ["2", "permissions.test.ts", "Role permission engine", "Asserts role-guarding logic and hierarchy resolution", "Pass"],
        ["3", "api-client-security.test.ts", "Edge security headers", "Verifies bearer token attachment and credential sanitization", "Pass"],
        ["4", "api-client-idempotency.test.ts", "Idempotency handler", "Asserts UUIDv4 idempotency key generation on mutating calls", "Pass"],
        ["5", "test_phase4_e2e_isolation.py", "Multi-tenant RAG pipeline", "Asserts strict student_id isolation across full AI lifecycle", "Pass"]
    ]
    update_table(doc.tables[48], t48_data, has_header=True)

    # =========================================================================
    # 8. CHAPTER 7: CONCLUSION & FUTURE WORK
    # =========================================================================
    print("Updating Chapter 7: Conclusion & Future Work...")
    set_para_text(doc.paragraphs[701], "Chapter 7")
    set_para_text(doc.paragraphs[702], "Conclusion")
    set_para_text(doc.paragraphs[704], "7 Conclusion")

    set_para_text(
        doc.paragraphs[705],
        "SmartEdu has been successfully designed, implemented, and verified as an enterprise-scale distributed educational platform. "
        "By integrating twelve microservices, an adaptive public campus gateway, and an autonomous AI Self-Learning Studio, the platform "
        "resolves the operational fragmentation, cognitive friction, and ungrounded AI risks that challenge modern higher education institutions."
    )
    set_para_text(
        doc.paragraphs[706],
        "The project demonstrates that generative artificial intelligence can be safely and productively integrated into formal academic environments "
        "when governed by strict architectural constraints: pairing Google Gemini with a cyclical LangGraph state machine grounds practice tests in "
        "official course materials; structuring question generation across Bloom's Taxonomy tiers guarantees cognitive rigor; step-by-step KaTeX "
        "derivations provide transparent explanations for STEM questions; and the Topic Mastery Radar actively remediates weaknesses by allocating "
        "70% of questions to identified knowledge gaps."
    )
    set_para_text(
        doc.paragraphs[707],
        "Simultaneously, the Universal Adaptive Gateway eliminates login friction for public campus inquiries, making timetable matrices, classroom "
        "vacancies, transit arrival ETAs, and campus directories accessible instantly. Supported by twelve isolated database schemas, RabbitMQ event "
        "messaging, and a GAAP-compliant double-entry general ledger, SmartEdu achieves high security, transactional integrity, and non-repudiation. "
        "Verified across 1,864 backend tests, 41 frontend tests, clean TypeScript compilation, and comprehensive Playwright journeys, SmartEdu represents "
        "a complete, production-ready educational management ecosystem."
    )

    # 7.1 Future Work
    set_para_text(doc.paragraphs[708], "7.1 Future Work")
    set_para_text(doc.paragraphs[709], "7.1.1 Mobile Push Notifications & Progressive Web App Offline Mode")
    set_para_text(doc.paragraphs[710], "Extend the React 19 frontend into a full Progressive Web App (PWA) with Service Worker caching for offline timetable access and Web Push notifications for match starts and transit alerts.")

    set_para_text(doc.paragraphs[711], "7.1.2 Biometric Edge Hardware Integration for Classrooms")
    set_para_text(doc.paragraphs[712], "Interface low-cost edge IoT devices (such as ESP32 microcontrollers with optical fingerprint or RFID readers) with the Attendance Service (:8003) to automate lecture attendance at classroom entry doors.")

    set_para_text(doc.paragraphs[713], "7.1.3 Multi-Campus Cross-Federation Protocol")
    set_para_text(doc.paragraphs[714], "Develop an inter-campus federation protocol enabling multi-campus systems (such as COMSATS Islamabad, Sahiwal, Lahore, and Abbottabad) to share course catalogs and transcripts securely.")

    set_para_text(doc.paragraphs[715], "7.1.4 Urdu Natural Language Interface & Speech Interaction")
    set_para_text(doc.paragraphs[716], "Fine-tune bilingual LoRA adapters on Google Gemini and Whisper to support speech-to-text queries in Urdu and Roman Urdu for transit schedules and administrative queue inquiries.")

    set_para_text(doc.paragraphs[717], "7.1.5 Automated HEC Compliance & Accreditation Data Exporters")
    set_para_text(doc.paragraphs[718], "Implement automated reporting modules that compile course learning outcomes (CLOs) and program learning outcomes (PLOs) directly into HEC and NCEAC accreditation self-assessment reports.")

    set_para_text(doc.paragraphs[719], "7.1.6 GPS Hardware Transit Telemetry with LoRaWAN Tracking")
    set_para_text(doc.paragraphs[720], "Deploy vehicle-mounted GPS transponders utilizing LoRaWAN or cellular telemetry to stream sub-second geographic bus coordinates to the Transit Service, replacing estimated models with live GPS map overlays.")

    set_para_text(doc.paragraphs[721], "7.1.7 Advanced Predictive Early-Warning Intervention Engine")
    set_para_text(doc.paragraphs[722], "Train predictive classification models on student attendance trends, quiz attempts, and historical semester grades to identify at-risk students several weeks prior to final examinations.")

    # =========================================================================
    # 9. REFERENCES & APPENDICES
    # =========================================================================
    print("Updating References & Appendices (Tables 49 to 51)...")
    set_para_text(doc.paragraphs[723], "References", bold=True, size_pt=18.0)

    # Table 49: Table A.1 API Endpoint Catalog
    set_para_text(doc.paragraphs[760], "Appendix A: API Endpoint Catalog", bold=True, size_pt=18.0)
    t49_data = [
        ["Method", "Route", "Purpose", "Access"],
        ["POST", "/api/v1/identity/auth/register", "Register user profile & credentials", "Public"],
        ["POST", "/api/v1/identity/auth/token", "Authenticate user & issue RS256 JWT", "Public"],
        ["POST", "/api/v1/identity/auth/refresh", "Rotate refresh cookie & re-issue token", "Public (Cookie)"],
        ["POST", "/api/v1/identity/auth/logout", "Revoke active refresh token in database", "Authenticated"],
        ["GET", "/api/v1/academic/courses", "List academic course catalog", "Authenticated"],
        ["GET", "/api/v1/academic/enrollments/student", "Retrieve student enrolled course details", "student"],
        ["GET", "/api/v1/attendance/summary", "Cumulative attendance percentage & dial", "student"],
        ["POST", "/api/v1/attendance/sessions/record", "Bulk mark class lecture attendance", "teacher"],
        ["GET", "/api/v1/scheduling/timetable/student", "Query section timetable by code (e.g. BCS-7C)", "Public / Student"],
        ["GET", "/api/v1/scheduling/timetable/teacher", "Query faculty teaching timetable", "Public / Teacher"],
        ["GET", "/api/v1/facility/rooms/free", "Query vacant rooms by day, slot, block", "Public"],
        ["POST", "/api/v1/facility/rooms/reserve", "Reserve vacant room for 90-minute hold", "student"],
        ["GET", "/api/v1/transit/routes", "List city routes and shuttle lines", "Public"],
        ["GET", "/api/v1/transit/routes/{id}/itinerary", "Stop-by-stop schedule & arrival ETAs", "Public"],
        ["GET", "/api/v1/campushub/directory", "Multi-division directory & queue tokens", "Public"],
        ["GET", "/api/v1/events/sports/fixtures", "Sports Gala match fixtures & brackets", "Public"],
        ["GET", "/api/v1/learning/self-learning/subjects", "List student custom learning subjects", "student"],
        ["POST", "/api/v1/learning/self-learning/subjects", "Create new student learning subject", "student"],
        ["POST", "/api/v1/learning/self-learning/materials", "Upload & index PDF/DOCX/PPTX slides", "student"],
        ["POST", "/api/v1/learning/self-learning/tests/gen", "LangGraph Bloom's test generator", "student"],
        ["POST", "/api/v1/learning/self-learning/tests/sub", "Submit attempt & get diagnostic grade", "student"],
        ["GET", "/api/v1/learning/self-learning/analytics", "Retrieve topic mastery & radar data", "student"],
        ["GET", "/api/v1/finance/invoices/student", "Query semester fee invoice & installments", "student"],
        ["POST", "/api/v1/finance/checkout/settle", "Settle fee invoice via 1Link adapter", "student"],
        ["POST", "/api/v1/payroll/runs/execute", "Compute monthly faculty payroll run", "admin"],
        ["POST", "/api/v1/payroll/runs/{id}/approve", "Maker-checker dual approval of payroll", "admin (Distinct)"],
        ["GET", "/api/health", "Microservices health & readiness probes", "Public"]
    ]
    update_table(doc.tables[49], t49_data, has_header=True)

    # Table 50: Table B.1 Requirement Traceability Matrix
    set_para_text(doc.paragraphs[763], "Appendix B: Requirement Traceability Matrix", bold=True, size_pt=18.0)
    t50_data = [
        ["Requirement", "Backend Component", "Frontend Component", "Database Table(s)", "Test"],
        ["FR-001", "identity-service/app/services/auth.py", "pages/StudentLoginPage.tsx", "users, roles, refresh_tokens", "test_security.py"],
        ["FR-002", "learning-service/app/services/document_parser.py", "MaterialLibraryTab.tsx", "study_materials, student_quotas", "test_phase4_e2e_isolation.py"],
        ["FR-003", "learning-service/app/services/document_parser.py", "MaterialLibraryTab.tsx", "study_materials.sha256", "test_phase4_e2e_isolation.py"],
        ["FR-004", "learning-service/app/services/gemini_client.py", "PracticeTestsTab.tsx", "learning_document_chunks", "test_phase4_e2e_isolation.py"],
        ["FR-005", "learning-service/app/services/mcq_generator.py", "PracticeTestsTab.tsx", "assessments, questions", "test_phase4_e2e_isolation.py"],
        ["FR-006", "learning-service/app/services/mcq_generator.py", "KaTeXViewer.tsx, TestRunner.tsx", "questions.latex_proof", "AssessmentDeadline.test.tsx"],
        ["FR-007", "learning-service/app/services/self_learning_service.py", "TestReviewScreen.tsx", "assessment_attempts", "test_phase4_e2e_isolation.py"],
        ["FR-008", "learning-service/app/services/self_learning_service.py", "TopicMasteryRadarChart.tsx", "topic_mastery_profiles", "test_phase4_e2e_isolation.py"],
        ["FR-009", "learning-service/app/services/self_learning_service.py", "MasteryAnalyticsTab.tsx", "assessments.generation_mode", "test_phase4_e2e_isolation.py"],
        ["FR-010", "api/index.py (Gateway Router)", "pages/CampusExplorerPage.tsx", "Gateway Registry Objects", "CampusExplorerPage.test.tsx"],
        ["FR-011", "scheduling-service/app/services/timetable.py", "components/timetable/TimetableHub.tsx", "timetable_slots, classrooms", "timetable-engine.test.ts"],
        ["FR-012", "facility-service/app/services/facilities.py", "DynamicSpaceFinder.tsx", "rooms, room_reservations", "space-finder.test.ts"],
        ["FR-013", "facility-service/app/services/transit.py", "SmartTransitFleetTelemetry.tsx", "transit_routes, route_stops", "transit-telemetry.test.ts"],
        ["FR-014", "finance-service/app/services/ledger.py", "pages/student/StudentFinancePage.tsx", "invoices, journal_entries", "test_finance_ledger.py"],
        ["FR-015", "platform-service/app/services/audit.py", "pages/admin/AdminPlatformPage.tsx", "security_audit_logs", "test_audit_security.py"],
        ["NFR-001", "api/index.py (Unified Serverless Gateway)", "Production Vite SPA", "All 12 Database Schemas", "Automated Benchmark Suite"],
        ["NFR-003", "identity-service/app/security/jwt.py", "features/auth/AuthContext.tsx", "users.password_hash", "test_security.py"],
        ["NFR-004", "All Services (Foreign Key Scoping)", "ProtectedRoute.tsx", "student_id Scoped Columns", "test_phase4_e2e_isolation.py"]
    ]
    update_table(doc.tables[50], t50_data, has_header=True)

    # Table 51: Table C.1 Environment Configuration
    set_para_text(doc.paragraphs[765], "Appendix C: Environment Configuration", bold=True, size_pt=18.0)
    t51_data = [
        ["Variable", "Default", "Secret", "Purpose"],
        ["ENVIRONMENT", "development", "No", "Runtime environment (development, staging, production)"],
        ["DATABASE_URL", "postgresql+psycopg://...", "Yes", "Neon PostgreSQL connection with PgBouncer connection pooling"],
        ["POSTGRES_URL", "None", "Yes", "Cloud provider database connection URL fallback"],
        ["JWT_PRIVATE_KEY_PEM", "In-Process RSA 2048-bit Key", "Yes", "RSA private key used by Identity Service to sign client access tokens"],
        ["JWT_KEY_ID", "identity-dev-1", "No", "Key identifier embedded in JWT headers (kid) for JWKS lookup"],
        ["JWT_ISSUER", "http://localhost:8001", "No", "Expected JWT issuer claim (iss)"],
        ["INTERNAL_SERVICE_PRIVATE_KEY_PEM", "In-Process Ed25519 Key", "Yes", "Asymmetric Ed25519 private key for inter-service token minting"],
        ["INTERNAL_SERVICE_KEY_ID", "internal-service-key-1", "No", "Key identifier for internal microservice communication headers"],
        ["GEMINI_API_KEY", "None", "Yes", "Google Gemini API key powering LLM generation and vector embeddings"],
        ["GEMINI_MODEL", "gemini-2.0-flash", "No", "Target Large Language Model identifier"],
        ["GEMINI_EMBEDDING_MODEL", "text-embedding-004", "No", "Target vector embedding model identifier (768 dimensions)"],
        ["REDIS_URL", "redis://localhost:56380/0", "Yes", "Redis connection string for distributed rate limiting and idempotency"],
        ["RABBITMQ_URL", "amqp://guest:guest@localhost:55672/", "Yes", "AMQP connection string for asynchronous domain event bus"],
        ["MINIO_ENDPOINT", "localhost:59000", "No", "Private S3 educational object storage endpoint"],
        ["SECURITY_TOKEN_PEPPER", "smartedu-serverless-pepper", "Yes", "Cryptographic salt pepper for sensitive token hashing"],
        ["VITE_API_GATEWAY_URL", "http://localhost:18080", "No", "Public HTTPS URL of deployed API Gateway consumed by Vite frontend"]
    ]
    update_table(doc.tables[51], t51_data, has_header=True)

    # Save document
    print(f"Saving finalized document to {OUTPUT_PATH}...")
    doc.save(str(OUTPUT_PATH))
    print("=" * 80)
    print("SUCCESS: FINAL FORMATTED SMARTEDU FYP REPORT GENERATED!")
    print(f"Saved at: {OUTPUT_PATH} (Size: {os.path.getsize(OUTPUT_PATH):,} bytes)")
    print("=" * 80)

if __name__ == "__main__":
    main()
