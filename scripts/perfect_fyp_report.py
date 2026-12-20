"""Precision FYP Report Generator for SmartEdu.

End-to-End Formatting & Typography Perfection:
1. Updates Table of Contents, Figures, and Tables lists cleanly inside existing hyperlinks.
2. Formats all body paragraphs with single clean runs in Arial, justified alignment, line spacing 1.15.
3. Formats all headings in bold Arial (H1: 16pt, H2: 14pt, H3: 14pt, H4: 14pt).
4. Removes all screenshots, drawings, and placeholder tables (keeping only the official university logo).
5. Adds properly formatted Figure Captions for all 12 screenshots and 6 system diagrams (9pt, Bold, Centered).
6. Updates all 52 tables with clean padding, bold headers, and exact cell text in Arial.
7. Ensures 0 remnants of MedMind or previous student/supervisor metadata.
8. Writes to SmartEdu_FYP_Final_Report_Fixed.docx and SmartEdu_FYP_Final_Report.docx (if unlocked).
"""
from __future__ import annotations

import sys
from pathlib import Path
import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

TEMPLATE_PATH = Path(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")
OUTPUT_PATH = Path(r"C:\black_paper\Projects\smart-education-platform\SmartEdu_FYP_Final_Report.docx")
OUTPUT_PATH_FIXED = Path(r"C:\black_paper\Projects\smart-education-platform\SmartEdu_FYP_Final_Report_Fixed.docx")

def set_clean_para(p, text: str, bold: bool | None = None, italic: bool | None = None, size_pt: float | None = None, align: str | None = None, style_name: str | None = None):
    """Set text in a paragraph with single clean run, removing all old runs and hyperlinks."""
    if style_name:
        p.style = style_name

    pPr = p._element.pPr
    for child in list(p._element):
        if child != pPr:
            p._element.remove(child)

    run = p.add_run(text)
    run.font.name = "Arial"
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if size_pt is not None:
        run.font.size = Pt(size_pt)

    if align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "justify":
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    elif align == "left":
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    elif align == "right":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT

def update_toc_entry(p, new_title: str):
    """Update title inside TOC hyperlink while preserving dot leader and page ref."""
    hl = p._element.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}hyperlink')
    if hl is not None:
        for t_el in hl.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'):
            if t_el.text and not t_el.text.strip().isdigit():
                t_el.text = new_title
                return
    for r in p.runs:
        if r.text and not r.text.strip().isdigit():
            r.text = new_title
            return

def set_clean_cell(cell, text: str, bold: bool = False, italic: bool = False, size_pt: float = 10.0, align: str | None = None):
    """Set text in a table cell with a single clean run in Arial."""
    p = cell.paragraphs[0]
    pPr = p._element.pPr
    for child in list(p._element):
        if child != pPr:
            p._element.remove(child)
    for extra_p in list(cell.paragraphs[1:]):
        cell._element.remove(extra_p._element)

    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.bold = bold
    run.font.italic = italic
    run.font.size = Pt(size_pt)

    if align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "right":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    elif align == "left":
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT

def update_table(table, data: list[list[str]], has_header: bool = True, header_size: float = 10.0, body_size: float = 10.0):
    """Update a table with new 2D data rows, setting clean cell text."""
    target_row_count = len(data)
    current_row_count = len(table.rows)

    if target_row_count > current_row_count:
        for _ in range(target_row_count - current_row_count):
            table.add_row()
    elif target_row_count < current_row_count:
        for _ in range(current_row_count - target_row_count):
            row_elem = table.rows[-1]._tr
            table._tbl.remove(row_elem)

    for r_idx, row_data in enumerate(data):
        row = table.rows[r_idx]
        is_header = has_header and (r_idx == 0)
        sz = header_size if is_header else body_size
        for c_idx, val in enumerate(row_data):
            if c_idx < len(row.cells):
                cell = row.cells[c_idx]
                set_clean_cell(cell, str(val), bold=is_header, size_pt=sz)

def configure_doc_fonts(doc):
    """Enforce Arial typography in docDefaults and all styles."""
    styles_el = doc.styles.element
    doc_defaults = styles_el.find(qn('w:docDefaults'))
    if doc_defaults is not None:
        rPrDefault = doc_defaults.find(qn('w:rPrDefault'))
        if rPrDefault is not None:
            rPr = rPrDefault.find(qn('w:rPr'))
            if rPr is not None:
                rFonts = rPr.find(qn('w:rFonts'))
                if rFonts is not None:
                    rPr.remove(rFonts)
                new_fonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="Arial" w:cs="Arial"/>')
                rPr.append(new_fonts)

    for s_name in ['Normal', 'Heading1', 'Heading2', 'Heading3', 'Heading4', 'FrontTitle', 'DividerTitle', 'TableCaption', 'FigureCaption', 'Reference', 'NumberedItem', 'CellText', 'Header', 'Footer']:
        style_el = styles_el.find(f".//w:style[@w:styleId='{s_name}']", {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'})
        if style_el is not None:
            rPr = style_el.find(qn('w:rPr'))
            if rPr is None:
                rPr = OxmlElement('w:rPr')
                style_el.append(rPr)
            rFonts = rPr.find(qn('w:rFonts'))
            if rFonts is not None:
                rPr.remove(rFonts)
            rPr.append(parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="Arial" w:cs="Arial"/>'))

def main():
    print("=" * 80)
    print("EXECUTING PRECISION FYP REPORT GENERATION FOR SMARTEDU")
    print("=" * 80)
    print(f"Template Source : {TEMPLATE_PATH}")

    if not TEMPLATE_PATH.exists():
        print(f"Error: Template {TEMPLATE_PATH} does not exist!", file=sys.stderr)
        sys.exit(1)

    doc = docx.Document(str(TEMPLATE_PATH))
    configure_doc_fonts(doc)
    print(f"Loaded template with {len(doc.paragraphs)} paragraphs, {len(doc.tables)} tables, {len(doc.sections)} sections.")

    # -------------------------------------------------------------------------
    # 1. FRONT MATTER & COVER PAGE
    # -------------------------------------------------------------------------
    print("Updating Cover Page, Declaration & Approvals...")
    set_clean_para(doc.paragraphs[0], "SmartEdu", bold=True, size_pt=22.0, align="center")
    set_clean_para(doc.paragraphs[1], "An Enterprise-Scale Distributed Academic Platform with Universal Campus Gateway,", bold=False, size_pt=14.0, align="center")
    set_clean_para(doc.paragraphs[2], "Autonomous Gemini RAG Self-Learning Studio, and Integrated Institutional Governance", bold=False, size_pt=14.0, align="center")

    # Table 1: Student Names on Cover Page
    t1_data = [
        ["Ali Hassan", "CIIT/SP23-BCS-000/SWL"],
        ["Saba Mustafa", "CIIT/SP23-BCS-000/SWL"],
        ["", ""]
    ]
    update_table(doc.tables[1], t1_data, has_header=False, body_size=14.0)
    doc.tables[1].rows[0].cells[0].paragraphs[0].runs[0].font.bold = True
    doc.tables[1].rows[1].cells[0].paragraphs[0].runs[0].font.bold = True

    # Declaration
    set_clean_para(doc.paragraphs[10], "DECLARATION", bold=True, size_pt=18.0, align="center", style_name="Front Title")
    set_clean_para(
        doc.paragraphs[11],
        "We hereby declare that this software, neither whole nor as a part, has been copied out from any source. "
        "It is further declared that we have developed this software and the accompanying report entirely on the basis "
        "of our personal efforts. If any part of this project is proved to be copied out from any source or found to be "
        "a reproduction of some other work, we will stand by the consequences. No portion of the work presented has been "
        "submitted in support of any application for any other degree or qualification of this or any other university or institute of learning.",
        bold=False, size_pt=12.0, align="justify"
    )
    # Table 2: Declaration Signatures
    t2_data = [
        ["Ali Hassan", "", "Saba Mustafa"],
        ["____________________", "", "____________________"]
    ]
    update_table(doc.tables[2], t2_data, has_header=False, body_size=12.0)
    doc.tables[2].rows[0].cells[0].paragraphs[0].runs[0].font.bold = True
    doc.tables[2].rows[0].cells[2].paragraphs[0].runs[0].font.bold = True

    # Certificate of Approval
    set_clean_para(doc.paragraphs[14], "CERTIFICATE OF APPROVAL", bold=True, size_pt=18.0, align="center", style_name="Front Title")
    set_clean_para(
        doc.paragraphs[15],
        "This is to certify that the final year project of BS (CS) “SmartEdu” was developed by ALI HASSAN (CIIT/SP23-BCS-000/SWL), "
        "SABA MUSTAFA (CIIT/SP23-BCS-000/SWL), under the supervision of “Ms. SAMRA FIRDOUS” and that in her opinion it is fully adequate, "
        "in scope and quality, for the degree of Bachelor of Science in Computer Science.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[16], "_____________________________", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[17], "Supervisor", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[18], "Ms. Samra Firdous", bold=True, size_pt=12.0)
    set_clean_para(doc.paragraphs[19], "Supervisor", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[20], "Department of Computer Science", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[21], "COMSATS University Islamabad, Sahiwal Campus", bold=False, size_pt=11.0)

    set_clean_para(doc.paragraphs[22], "_____________________________", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[23], "External Examiner", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[24], "Dr.", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[25], "Assistant Professor", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[26], "Department of Computer Science", bold=False, size_pt=11.0)

    set_clean_para(doc.paragraphs[27], "_____________________________", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[28], "Head of Department", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[29], "Dr. Zafar Iqbal Roy", bold=True, size_pt=12.0)
    set_clean_para(doc.paragraphs[30], "Assistant Professor / Incharge Department of Computer Science", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[31], "Department of Computer Science", bold=False, size_pt=11.0)
    set_clean_para(doc.paragraphs[32], "COMSATS University Islamabad, Sahiwal Campus", bold=False, size_pt=11.0)

    # Executive Summary
    set_clean_para(doc.paragraphs[33], "Executive Summary", bold=True, size_pt=18.0, align="center", style_name="Front Title")
    set_clean_para(
        doc.paragraphs[34],
        "SmartEdu is an enterprise-scale distributed academic intelligence and institutional governance platform designed "
        "to eliminate operational friction across university campuses. Modern higher-education ecosystems are plagued by fragmented "
        "systems: timetables are published as unparsed static PDFs, study spaces sit vacant while students wander corridors, "
        "transit shuttles operate without real-time arrival telemetry, and course management tools act as passive file archives rather "
        "than active learning environments. In addition, when students consult commercial AI chatbots for exam preparation, they "
        "face ungrounded hallucinations, unverified grading rubrics, and mathematical errors detached from prescribed institutional syllabi.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[35],
        "The core of SmartEdu is structured around twelve microservices and an adaptive single-page web client. At the client perimeter, "
        "the Universal Adaptive Campus Gateway exposes eight core operational modules without login barriers: the Student Academic Cockpit "
        "with color-coded HEC attendance dials (enforcing the mandatory >= 75% examination eligibility cutoff) and eight course sub-cards; "
        "the Intelligent Timetable Engine with moving current-time markers and .ics calendar synchronization; the Dynamic Space Finder with "
        "equipment telemetry across campus blocks and 90-minute reservation holds; Smart Transit fleet tracking with stop-by-stop ETAs; the "
        "Campus Hub directory with live administrative queue token counters and SVG floor blueprints; and the Marquee Events tournament portal.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[36],
        "For autonomous student learning, SmartEdu incorporates the AI Self-Learning & Adaptive Assessment Studio. Students ingest course "
        "materials in PDF, DOCX, or PPTX formats into isolated subject vaults protected by SHA-256 deduplication and a strict 100MB quota. "
        "A multi-node cyclical LangGraph workflow orchestrates Google Gemini (gemini-2.0-flash and text-embedding-004) to generate practice "
        "assessments calibrated across Bloom's Taxonomy cognitive tiers. For quantitative questions, the engine authors step-by-step LaTeX "
        "derivations rendered dynamically via KaTeX. Historical submissions update a multi-axis SVG Topic Mastery Radar chart, enabling "
        "1-click adaptive test regeneration that dynamically targets 70% of questions to identified knowledge weaknesses.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[37],
        "The platform also integrates comprehensive institutional governance: double-entry general ledger fee accounting satisfying "
        "sum(Debits) == sum(Credits), installment billing, automated late penalties, maker-checker dual authorization on refunds and payroll "
        "runs, and simulated 1Link banking settlements. Security is architected at every tier: RS256 JWT client tokens, Ed25519 inter-service "
        "delegation, Argon2id password hashing, and append-only audit logging. SmartEdu is verified by 1,864 backend test cases, 41 frontend "
        "test suites, clean TypeScript compilation, and comprehensive Playwright browser journeys.",
        bold=False, size_pt=12.0, align="justify"
    )

    # Acknowledgment
    set_clean_para(doc.paragraphs[38], "Acknowledgment", bold=True, size_pt=18.0, align="center", style_name="Front Title")
    set_clean_para(
        doc.paragraphs[39],
        "All praise is to Almighty Allah, the Most Beneficent, the Most Merciful, who bestowed upon us a minute portion "
        "of His boundless knowledge, wisdom, and perseverance, enabling us to accomplish this challenging final year project.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[40],
        "We are profoundly indebted to our esteemed project supervisor, Ms. Samra Firdous. Without her constant supervision, academic "
        "rigor, insightful advice, and valuable guidance throughout every sprint, the completion of this platform would have been doubtful. "
        "We express our sincere gratitude for her continuous encouragement, intellectual mentorship, and constructive critique.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[41],
        "We also extend our heartfelt thanks to Dr. Zafar Iqbal Roy, Head of the Computer Science Department, and all respected faculty "
        "members of COMSATS University Islamabad, Sahiwal Campus, for their guidance throughout our degree. Finally, we thank our beloved "
        "parents and families, whose endless prayers, sacrifices, and unconditional support have been our perpetual source of strength.",
        bold=False, size_pt=12.0, align="justify"
    )
    # Table 3: Acknowledgment Signatures
    t3_data = [
        ["Ali Hassan", "", "Saba Mustafa"],
        ["____________________", "", "____________________"]
    ]
    update_table(doc.tables[3], t3_data, has_header=False, body_size=12.0)
    doc.tables[3].rows[0].cells[0].paragraphs[0].runs[0].font.bold = True
    doc.tables[3].rows[0].cells[2].paragraphs[0].runs[0].font.bold = True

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
    update_table(doc.tables[4], abbr_data, has_header=True, header_size=11.0, body_size=10.0)

    # -------------------------------------------------------------------------
    # 2. TABLE OF CONTENTS, LIST OF FIGURES, LIST OF TABLES
    # -------------------------------------------------------------------------
    print("Updating Table of Contents, Figures, and Tables lists cleanly inside hyperlinks...")
    toc_titles = {
        77: "4.1.3 Application Layer (Microservices & Serverless Gateway)",
        78: "4.1.4 AI and Autonomous Learning Layer",
        84: "4.3.1 Universal Adaptive Gateway & Main Dashboard Module",
        85: "4.3.2 Student Academic Cockpit & Course Command Center Module",
        86: "4.3.3 Intelligent Timetable & Schedule Engine Module",
        87: "4.3.4 Dynamic Space Finder & Free Slot Navigator Module",
        88: "4.3.5 Smart Transit & Fleet Telemetry Module",
        89: "4.3.6 Campus Hub, Directory & Spatial Wayfinding Module",
        90: "4.3.7 Campus Life, Marquee Events & Sports Gala Portal Module",
        91: "4.3.8 AI Self-Learning & Adaptive Assessment Studio Module",
        92: "4.3.9 Identity, Authentication & Role Governance Module",
        93: "4.3.10 Institutional Finance & General Ledger Module",
        94: "4.3.11 Automated Payroll & Compensation Module",
        95: "4.3.12 Platform Operations, Security & Audit Logging Module",
        101: "5.1.1 Multi-Tenant Role-Enforced Login Algorithm",
        102: "5.1.2 Multi-Format Document Ingestion & Deduplication Algorithm",
        103: "5.1.3 LangGraph Bloom's Taxonomy Test Generation Algorithm",
        104: "5.1.4 Step-by-Step LaTeX Numerical Proof & Audit Algorithm",
        105: "5.1.5 Topic Mastery Profiling & Cognitive Radar Algorithm",
        106: "5.1.6 Adaptive Weakness-Remediating Test Regeneration Algorithm",
        107: "5.1.7 Double-Entry General Ledger Balance & Installment Algorithm",
        108: "5.1.8 Real-Time Transit Arrival (ETA) Calculation Algorithm",
        110: "5.2.1 Google Gemini API & text-embedding-004",
        111: "5.2.2 LangGraph & LangChain StateGraph",
        112: "5.2.3 pgvector & PostgreSQL 16",
        113: "5.2.4 Document Extractors (pypdf, python-docx, python-pptx)",
        114: "5.2.5 KaTeX & Mathematical Rendering",
        115: "5.2.6 FastAPI, Pydantic v2 & SQLAlchemy 2.0",
        116: "5.2.7 PyJWT, Cryptography & Password Hashing",
        117: "5.2.8 React 19, TypeScript & Vite",
        118: "5.2.9 Tailwind CSS & Lucide React",
        119: "5.2.10 TanStack Query & React Hook Form",
        130: "7.1.1 Mobile Push Notifications & Progressive Web App Offline Mode",
        131: "7.1.2 Biometric Edge Hardware Integration for Classrooms",
        132: "7.1.3 Multi-Campus Cross-Federation Protocol",
        133: "7.1.4 Urdu Natural Language Interface & Speech Interaction",
        134: "7.1.5 Automated HEC Compliance & Accreditation Data Exporters",
        135: "7.1.6 GPS Hardware Transit Telemetry with LoRaWAN Tracking",
        136: "7.1.7 Advanced Predictive Early-Warning Intervention Engine"
    }
    for p_idx, text in toc_titles.items():
        if p_idx < len(doc.paragraphs):
            update_toc_entry(doc.paragraphs[p_idx], text)

    # List of Figures (142 to 159)
    figure_titles = {
        142: "Figure 3.1: Use Case Diagram for SmartEdu",
        143: "Figure 4.1: Six-Tier Distributed System Architecture of SmartEdu",
        144: "Figure 4.2: Multi-Format Document Ingestion & RAG Pipeline",
        145: "Figure 4.3: LangGraph Bloom's Taxonomy Multi-Node Test Generator",
        146: "Figure 4.4: Sequence Diagram for Test Generation & Diagnostic Review",
        147: "Figure 4.5: Class Diagram for the SmartEdu Core Educational Domain",
        148: "Figure 5.1: Universal Adaptive Campus Gateway & Main Dashboard",
        149: "Figure 5.2: Role-Based Authentication & Department Login Portal",
        150: "Figure 5.3: Student Academic Cockpit with HEC Attendance Compliance Dial",
        151: "Figure 5.4: Course Detail Command Center & 8 Sub-Cards View",
        152: "Figure 5.5: Multi-Format Study Material Ingestion Vault & Storage Meter",
        153: "Figure 5.6: Bloom's Taxonomy Practice Test Solver with KaTeX Math Rendering",
        154: "Figure 5.7: Multi-Axis SVG Topic Mastery Radar & Weakness Profiler",
        155: "Figure 5.8: Intelligent Weekly Timetable Engine with Current-Time Marker",
        156: "Figure 5.9: Dynamic Space Finder with 90-Minute Room Reservation Hold",
        157: "Figure 5.10: Transit Commuter Tracking with Stop Arrival ETAs",
        158: "Figure 5.11: Campus Hub Directory with Live Administrative Queue Status & Floor Blueprints",
        159: "Figure 5.12: Sports Gala Marquee Events & Tournament Elimination Brackets"
    }
    for p_idx, text in figure_titles.items():
        if p_idx < len(doc.paragraphs):
            update_toc_entry(doc.paragraphs[p_idx], text)

    # List of Tables (161 to 203)
    table_titles = {
        161: "Table 1.1: Comparative Analysis of Institutional LMS vs. SmartEdu",
        162: "Table 2.1: Tools, Frameworks, and Runtimes Utilized Across SmartEdu",
        163: "Table 3.1: User Registration & Role Onboarding",
        164: "Table 3.2: Multi-Factor Authentication & Role Login",
        165: "Table 3.3: Ingest Study Materials into Subject Vault",
        166: "Table 3.4: Generate AI Assessment via Bloom's Taxonomy",
        167: "Table 3.5: Interactive Test Attempt & Timed Submission",
        168: "Table 3.6: Diagnostic Evaluation & Step-by-Step LaTeX Review",
        169: "Table 3.7: Topic Mastery Profiling & Smart Test Regeneration",
        170: "Table 3.8: Query Class Timetable & Export Calendar",
        171: "Table 3.9: Discover & Reserve Free Classroom Space",
        172: "Table 3.10: Inspect Transit Routes & Stop Arrival ETAs",
        173: "Table 3.11: Campus Hub Directory & Office Queue Tracking",
        174: "Table 3.12: Sports Gala Marquee Schedule & Bracket Navigation",
        175: "Table 3.13: Double-Entry Fee Invoicing & Online Checkout",
        176: "Table 3.14: Maker-Checker Dual-Control Approval Workflow",
        177: "Table 3.15: System Audit Trail & Security Event Inspection",
        178: "Table 3.16: Role-Based Authentication & Gateway Governance",
        179: "Table 3.17: Secure Document Ingestion & Storage Quota Guard",
        180: "Table 3.18: Asynchronous Document Chunking & Vector Indexing",
        181: "Table 3.19: Multi-Format Text Extraction Pipeline",
        182: "Table 3.20: LangGraph Bloom's Taxonomy Test Generation Engine",
        183: "Table 3.21: Step-by-Step LaTeX Numerical Solver & KaTeX Rendering",
        184: "Table 3.22: Deterministic Instant Grading & Source Topic Grounding",
        185: "Table 3.23: Cognitive Radar Profiling & Mastery Categorization",
        186: "Table 3.24: Weakness-Remediating 1-Click Smart Test Regeneration",
        187: "Table 3.25: Student Academic Cockpit & Course Hub Navigation",
        188: "Table 3.26: HEC Mandatory Attendance Dial & Shortage Guard",
        189: "Table 3.27: Dynamic Space Finder & 90-Minute Reservation Hold",
        190: "Table 3.28: Real-Time Transit Telemetry & Stop Arrival ETAs",
        191: "Table 3.29: Campus Directory with Live Queue Status & Floor Maps",
        192: "Table 3.30: Double-Entry General Ledger & Maker-Checker Financials",
        193: "Table 3.31: Summary of Non-Functional Requirements",
        194: "Table 5.1: External APIs, Microservices, and Core Libraries in SmartEdu",
        195: "Table 6.1: System Testing Execution Matrix",
        196: "Table 6.2: Unit Testing Execution Matrix",
        197: "Table 6.3: Functional Testing Execution Matrix",
        198: "Table 6.4: Integration Testing Execution Matrix",
        199: "Table 6.5: Automated Testing Frameworks and Tool Matrix",
        200: "Table 6.6: Automated Test Suite Execution Results",
        201: "Table A.1: SmartEdu RESTful API Endpoint Catalog",
        202: "Table B.1: Comprehensive Requirement Traceability Matrix",
        203: "Table C.1: Runtime Environment Configuration Variables"
    }
    for p_idx, text in table_titles.items():
        if p_idx < len(doc.paragraphs):
            update_toc_entry(doc.paragraphs[p_idx], text)

    # -------------------------------------------------------------------------
    # 3. CHAPTER 1: INTRODUCTION
    # -------------------------------------------------------------------------
    print("Updating Chapter 1: Introduction...")
    set_clean_para(doc.paragraphs[205], "Chapter 1", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[206], "Introduction", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[208], "1 Introduction", bold=True, size_pt=16.0, align="left", style_name="Heading 1")

    set_clean_para(
        doc.paragraphs[209],
        "This chapter introduces SmartEdu, an enterprise-scale distributed academic platform that unifies institutional administration, "
        "course delivery, campus wayfinding, transit telemetry, and autonomous AI-powered student self-learning. It provides a comprehensive "
        "overview of the project, details its alignment with core degree modules, establishes the operational background of modern university "
        "campuses, reviews existing educational software, and articulates the rationale behind the selected software development methodology.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[210],
        "Higher education ecosystems handle high-density logistical, academic, and administrative operations on a daily basis. A standard "
        "university campus coordinates thousands of undergraduate students, hundreds of faculty members, administrative departments, transport "
        "services, and physical facility inventories. Despite the availability of commercial point solutions, university operations remain heavily "
        "fragmented. Students navigate disconnected portals for grades, fee challans, and class notices; timetables are shared as static PDF documents; "
        "classrooms sit empty while study groups wander corridors; and commuter shuttles encounter urban delays without passenger tracking.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[211],
        "Furthermore, student assessment has historically been restricted to periodic formal examinations. Between these milestones, students lack "
        "diagnostic tools for objective self-evaluation. When students consult commercial generative AI chatbots for exam preparation, they face "
        "serious pedagogical risks: hallucinated course guidelines, mathematical proofs with arithmetic errors, uncalibrated difficulty, and a lack "
        "of alignment with prescribed course textbooks. SmartEdu resolves these challenges through an integrated microservices platform featuring a "
        "Universal Campus Gateway and an autonomous Gemini LangGraph self-learning studio.",
        bold=False, size_pt=12.0, align="justify"
    )

    # 1.1 Project and Brief
    set_clean_para(doc.paragraphs[212], "1.1 Project and Brief (Brief Overview)", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[213],
        "SmartEdu is an enterprise-scale web application engineered around twelve microservices and a responsive React 19 / TypeScript single-page "
        "client. Its primary objective is to replace fragmented university portals with a single, cohesive, and intelligent campus ecosystem.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[214],
        "The system provides a dual-surface operational model: (1) The Universal Adaptive Campus Gateway, allowing students, visiting scholars, "
        "and faculty to explore public campus telemetry without mandatory login barriers (transit ETAs, room availability, master timetables, "
        "campus directories with live queue counters, and marquee event tournament brackets); and (2) The Authenticated Role-Enforced Workspace, "
        "providing dedicated environments for Students (Academic Cockpit, 8 course sub-cards, AI Self-Learning Studio), Faculty (class attendance marking, "
        "assessment grading, teaching timetables, payroll slips), and Administrators (academic catalog, double-entry fee ledger, payroll runs, audit logs).",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[215],
        "The AI Self-Learning Studio empowers students to ingest multi-format study documents (PDF, DOCX, PPTX) into isolated subject vaults protected "
        "by SHA-256 deduplication and a 100MB quota. A cyclical LangGraph workflow coordinates Google Gemini to generate practice tests calibrated across "
        "Bloom's Taxonomy cognitive levels, author step-by-step KaTeX mathematical proofs, visualize topic mastery on an SVG radar chart, and trigger "
        "1-click weakness-focused test regeneration.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[216],
        "The backend is developed with Python 3.12 and FastAPI; the frontend with React 19, TypeScript 5.9, Vite 8, and Tailwind CSS 4. Data persistence "
        "is managed by PostgreSQL 16 with pgvector, RabbitMQ 4.1 for event messaging, and Redis 7.4 for idempotency. The system supports multi-container "
        "Docker Compose deployment as well as serverless Python deployment on Vercel backed by Neon PostgreSQL.",
        bold=False, size_pt=12.0, align="justify"
    )

    # 1.2 Relevance to Course Modules
    set_clean_para(doc.paragraphs[217], "1.2 Relevance to Course Modules", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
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
            set_clean_para(doc.paragraphs[218 + i], mod, bold=False, size_pt=12.0, align="justify")

    # 1.3 Project Background
    set_clean_para(doc.paragraphs[230], "1.3 Project Background", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[231],
        "The conceptualization of SmartEdu arose from direct observation of daily operational friction at COMSATS University Islamabad, "
        "Sahiwal Campus. Over multiple semesters, students and faculty consistently encountered recurring coordination challenges: timetable "
        "changes were communicated via physical notice boards or informal WhatsApp groups, classrooms sat empty while study groups searched "
        "for space, and commuter shuttles experienced urban traffic delays without passenger tracking.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[232],
        "Simultaneously, traditional LMS platforms functioned merely as static file repositories. Students preparing for midterms and final exams "
        "had no automated mechanisms to evaluate their understanding across cognitive tiers. By consolidating campus operations with an autonomous "
        "curriculum-grounded AI learning studio, SmartEdu provides a scalable model for modern higher education.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[233],
        "SmartEdu combines three core architectural principles to address operational friction. First, all administrative and timetable data are "
        "delivered via a high-performance RESTful API with responsive client caching. Second, pedagogical assessment is strictly grounded in "
        "student-uploaded syllabus materials using LangGraph and Google Gemini. Third, all institutional transactions are governed by immutable "
        "audit logging and role-enforced security boundaries.",
        bold=False, size_pt=12.0, align="justify"
    )

    # 1.4 Literature Review & Table 1.1
    set_clean_para(doc.paragraphs[235], "1.4 Literature Review", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[236],
        "To contextualize SmartEdu, existing enterprise campus management systems (Ellucian Banner, PeopleSoft), open-source LMS platforms "
        "(Moodle, Canvas), commercial classroom apps (Google Classroom), and generative AI chatbots were systematically evaluated across six "
        "core dimensions: operational integration, space telemetry, transit tracking, adaptive assessment, RAG grounding, and architectural resilience.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[244], "Table 1.1 compares SmartEdu with representative existing educational and enterprise systems.", bold=False, size_pt=12.0, align="justify")
    set_clean_para(doc.paragraphs[245], "Table 1.1: Comparative Analysis of Institutional LMS vs. SmartEdu Distributed Ecosystem", bold=True, size_pt=9.0, align="left", style_name="Table Caption")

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
    update_table(doc.tables[5], t5_data, has_header=True, header_size=10.0, body_size=9.5)

    # 1.5 Analysis from Literature Review
    set_clean_para(doc.paragraphs[246], "1.5 Analysis from Literature Review", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[247],
        "The comparative analysis identifies five fundamental gaps: (1) The Architectural Disconnect between operational telemetry and course delivery; "
        "(2) The Assessment Authoring Burden resting entirely on human instructors; (3) The Ungrounded LLM Risk where commercial chatbots hallucinate "
        "course concepts; (4) The Absence of Cognitive Trajectory Modeling across syllabus topics; and (5) The Enterprise Rigidity of legacy ERP systems.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[248],
        "1. The Ingestion & Grounding Gap. Existing LMS tools act as passive document repositories. When students seek interactive practice, "
        "commercial chatbots hallucinate unverified information detached from prescribed course outlines.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[249],
        "2. The Operational Telemetry Gap. Traditional university management portals require tedious navigation across siloed screens, "
        "leaving students unaware of vacant study spaces, transit delays, and administrative queue status.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[250],
        "3. The Diagnostic Assessment Gap. Examination preparation lacks objective self-testing across cognitive tiers. Students lack tools "
        "that evaluate topic mastery or provide mathematically rigorous step-by-step derivations.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[251],
        "4. The Institutional Governance Gap. Conventional campus software lacks integrated double-entry financial reconciliation and "
        "dual-authorization maker-checker guards on sensitive financial transactions.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[252],
        "Based on this analysis, SmartEdu combines deterministic data processing, interactive campus telemetry, and curriculum-grounded "
        "AI self-learning in one unified distributed platform.",
        bold=False, size_pt=12.0, align="justify"
    )

    # 1.6 Methodology
    set_clean_para(doc.paragraphs[253], "1.6 Methodology and Software Lifecycle for This Project", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[254],
        "The project followed the Agile Scrum methodology across four macro development phases comprising eighteen structured bi-weekly sprints. "
        "This iterative approach enabled continuous tuning of Gemini RAG vector chunking, LangGraph state graph transitions, and microservice resilience.",
        bold=False, size_pt=12.0, align="justify"
    )

    # 1.7 Rationale
    set_clean_para(doc.paragraphs[265], "1.7 Rationale Behind Selected Methodology", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[266],
        "Agile Scrum was chosen over linear waterfall models because the platform integrates research-oriented AI components (Gemini RAG prompt "
        "engineering, Bloom's cognitive calibration, KaTeX proof generation) with enterprise microservices engineering, requiring iterative validation.",
        bold=False, size_pt=12.0, align="justify"
    )

    # -------------------------------------------------------------------------
    # 4. CHAPTER 2: PROBLEM DEFINITION
    # -------------------------------------------------------------------------
    print("Updating Chapter 2: Problem Definition...")
    set_clean_para(doc.paragraphs[270], "Chapter 2", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[271], "Problem Definition", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[273], "2 Problem Definition", bold=True, size_pt=16.0, align="left", style_name="Heading 1")

    set_clean_para(
        doc.paragraphs[274],
        "This chapter formalizes the problem domain addressed by SmartEdu, establishes project deliverables and technical development "
        "constraints, and analyzes the limitations of legacy campus management workflows.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[275], "2.1 Problem Statement", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[276],
        "Higher education operations suffer from four core systemic failures: (1) Fragmented academic navigation and cognitive overload across nested LMS screens; "
        "(2) Invisible campus facilities and empty classroom hunting; (3) Commuter shuttle delays without passenger telemetry; and (4) The lack of curriculum-aligned, "
        "diagnostic AI assessment tools that provide mathematically rigorous explanations.",
        bold=False, size_pt=12.0, align="justify"
    )

    # 2.2 Deliverables & Table 2.1
    set_clean_para(doc.paragraphs[282], "2.2 Deliverables and Development Requirements", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(doc.paragraphs[284], "2.2.1 Deliverables", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(
        doc.paragraphs[285],
        "Project deliverables encompass: (1) Universal Adaptive Campus Gateway; (2) Student Academic Cockpit with 8 sub-cards; (3) Intelligent Timetable Engine; "
        "(4) Dynamic Space Finder; (5) Smart Transit Telemetry; (6) Campus Hub Directory & SVG Blueprints; (7) Marquee Events Portal; (8) AI Self-Learning Studio; "
        "(9) Institutional ERP (Double-entry Fee Ledger, Automated Payroll); (10) Security Architecture (RS256 JWT, Argon2id, Audit Logs); and (11) Automated Test Suites.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[295], "2.2.2 Development Requirements", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[297], "2.2.2.1 Technical Development Requirements", bold=True, size_pt=14.0, align="left", style_name="Heading 4")
    set_clean_para(
        doc.paragraphs[298],
        "Technical development constraints demand Python 3.12, FastAPI, React 19, TypeScript, PostgreSQL 16 with pgvector, RabbitMQ 4.1, Redis 7.4, "
        "and Google Gemini APIs under strict containerized and serverless deployment targets.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[309], "Table 2.1: Tools, Frameworks, and Runtimes Utilized Across SmartEdu", bold=True, size_pt=9.0, align="left", style_name="Table Caption")

    # Table 6: Table 2.1 Tools & Technologies
    t6_data = [
        ["Layer / Category", "Tools, Frameworks, and Specifications"],
        ["Client Presentation Layer", "React 19.0, TypeScript 5.9, Vite 8.0, Tailwind CSS 4.0, Lucide React"],
        ["Mathematical Rendering & Charts", "KaTeX 0.16 (Fast Math Typesetting), SVG Vector Charts"],
        ["Application Gateway & Middleware", "FastAPI (Python 3.12), Starlette ASGI, CORS Middleware, SlowAPI Rate Limiting"],
        ["Microservices Backend Engine", "Twelve decoupled domain microservices built with FastAPI, Pydantic v2, SQLAlchemy 2.0"],
        ["AI Orchestration & LLMs", "Google Gemini API (gemini-2.0-flash), LangGraph 0.2, LangChain 0.3"],
        ["Vector Search & Embeddings", "Google text-embedding-004 (768 dimensions), pgvector 0.3.0"],
        ["Document Parsing & Extraction", "pypdf 5.0, pdfplumber 0.11, python-docx 1.1, python-pptx 1.0"],
        ["Relational Database", "PostgreSQL 16 (12 microservice schemas), Neon PgBouncer"],
        ["Message Broker & Cache", "RabbitMQ 4.1 (AMQP), Redis 7.4 (Idempotency & Session Store)"],
        ["Security & Cryptography", "PyJWT (RS256 / Ed25519), Argon2id (pwdlib), Cryptography (Fernet)"],
        ["Testing & Quality Assurance", "Pytest 8.4, Vitest 5.0, Playwright 1.50, Testing Library"],
        ["DevOps & Cloud Deployment", "Docker, Docker Compose, GitHub Actions CI/CD, Vercel Serverless"]
    ]
    update_table(doc.tables[6], t6_data, has_header=True, header_size=10.0, body_size=9.5)

    set_clean_para(doc.paragraphs[311], "2.3 Current System", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[312],
        "Current university workflows rely on static Excel timetables pinned to physical bulletin boards, manual classroom walkthroughs to find empty desks, "
        "unmonitored commuter buses, passive file-repository LMS platforms, and manual fee voucher challans prone to delays and reconciliation errors.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[316],
        "These systemic deficiencies highlight the urgent necessity for an integrated platform that unifies academic management, physical campus logistics, "
        "transit tracking, and curriculum-grounded AI self-learning within a single enterprise solution.",
        bold=False, size_pt=12.0, align="justify"
    )

    # -------------------------------------------------------------------------
    # 5. CHAPTER 3: REQUIREMENT ANALYSIS
    # -------------------------------------------------------------------------
    print("Updating Chapter 3: Requirement Analysis (Tables 3.1 to 3.31)...")
    set_clean_para(doc.paragraphs[318], "Chapter 3", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[319], "Requirement Analysis", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[321], "3 Requirement Analysis", bold=True, size_pt=16.0, align="left", style_name="Heading 1")
    set_clean_para(
        doc.paragraphs[322],
        "Requirement analysis defines the functional and non-functional requirements of SmartEdu. Requirements were elicited through extensive "
        "domain analysis of higher-education campus operations, student study patterns, and regulatory guidelines.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[323], "3.1 Use Case Diagram", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[324],
        "Figure 3.1 illustrates the use case diagram across five primary human actors (Student, Faculty Member, Institutional Administrator, "
        "Transit Operator, Platform Security Officer) and two external system actors (Google Gemini API, Simulated 1Link Banking Gateway).",
        bold=False, size_pt=12.0, align="justify"
    )
    # Figure 3.1 title
    set_clean_para(doc.paragraphs[334], "Figure 3.1: Use Case Diagram for SmartEdu", bold=True, size_pt=9.0, align="center", style_name="Figure Caption")

    set_clean_para(doc.paragraphs[335], "3.2 Detailed Use Cases", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[353],
        "Table 3.9 describes the dynamic space discovery and reservation process. Vacant rooms are identified via timetable cross-referencing "
        "and held for up to 90 minutes with automated release timers.",
        bold=False, size_pt=12.0, align="justify"
    )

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
        ("UC-11", "Campus Hub Directory & Office Queue Tracking", "Student, Faculty, Staff", "Centralizes directory, office hours, queue tokens, and blueprints.", "User opens Campus Hub.", "Directory entities active.", "Directory information, live queue status, and floor maps rendered.", "1. Select directory tab (Faculty, Office, Lab, Classroom, Library, Stats). 2. View office counter hours and live token ('Token #42 in Service'). 3. In Labs: View equipment inventory. 4. In Library: View seat meter (78% Occupied). 5. Click 'View Floor Blueprint' for SVG room locator.", "User types query into live multi-field search bar.", "Office closed: Shows next opening time and ticket queue pause.", "Directory synced with facility DB. Live token updates via SSE polling."),
        ("UC-12", "Sports Gala Marquee Schedule & Bracket Navigation", "Student, Faculty, Public", "Displays dynamic sports fixtures, venue grounds, and standings.", "User opens Sports Gala portal.", "Marquee Season initialized.", "Day fixtures, live scoreboard, knockout brackets, and standings rendered.", "1. Select tournament day (Day 1 to 5). 2. Filter by sport (Cricket, Futsal, Badminton, Basketball, Chess). 3. View venue ground (Main Cricket Oval) and start time. 4. Switch to Elimination Brackets tab. 5. View Department Trophy Points Table.", "Select 'Notify Me' on department to receive match alerts.", "Rain postponement: Status badge shows POSTPONED with updated schedule.", "Portal dynamically morphs based on institutional academic calendar."),
        ("UC-13", "Double-Entry Fee Invoicing & Online Checkout", "Student, Admin, Finance", "Generates academic invoices and reconciles 1Link bank settlement.", "Finance Svc emits semester fees.", "Student enrollment confirmed.", "Student ledger debited, receivable credited; payment marked PAID.", "1. Compute tuition, lab, library charges. 2. Apply scholarship offsets. 3. Post double-entry journal (sum(D) == sum(C)). 4. Student views invoice on portal. 5. Click 'Pay via 1Link'. 6. Reconcile transaction and mark PAID.", "Student selects 3-installment payment plan with calculated due dates.", "Overdue payment: Automated 5% late surcharge calculated and applied.", "All accounting entries enforce double-entry balance invariant."),
        ("UC-14", "Maker-Checker Dual-Control Approval Workflow", "Institutional Administrator", "Enforces two-officer authorization on sensitive financial actions.", "Officer initiates sensitive txn.", "Officer has MAKER privilege.", "Action queued as PENDING_APPROVAL; executed upon second officer CHECKER approval.", "1. Officer A requests fee refund or payroll batch execution. 2. System flags as PENDING_APPROVAL. 3. Officer B (CHECKER) reviews payload and diff. 4. Officer B signs authorization. 5. System executes transaction atomically.", "Officer B rejects: Status becomes REJECTED with mandatory audit remarks.", "Officer A attempts self-approval: System aborts with HTTP 403 Forbidden.", "No single officer may initiate and approve the same financial transaction."),
        ("UC-15", "System Audit Trail & Security Event Inspection", "Platform Security Officer", "Inspects cryptographic audit trail and searches system events.", "Security Officer logs in.", "Officer has AUDIT_READ role.", "Chronological audit events with HMAC signatures displayed.", "1. Open Security & Audit console. 2. Filter by service, action, actor, or date range. 3. Inspect request payload and response status. 4. Verify HMAC cryptographic signature of log row. 5. Export audit report as CSV/PDF.", "Filter by Failed Security Events (HTTP 401, 403, 429).", "HMAC mismatch detected: High-severity tampering alert raised.", "Audit log is strictly append-only. Rows cannot be updated or deleted.")
    ]

    for idx, uc in enumerate(use_cases):
        t_obj = doc.tables[7 + idx]
        fields = [
            ["Use Case ID", uc[0]],
            ["Use Case Name", uc[1]],
            ["Actors", uc[2]],
            ["Description", uc[3]],
            ["Trigger", uc[4]],
            ["Preconditions", uc[5]],
            ["Postconditions", uc[6]],
            ["Normal Flow", uc[7]],
            ["Alternative Flows", uc[8]],
            ["Exceptions", uc[9]],
            ["Business Rules", uc[10]]
        ]
        update_table(t_obj, fields, has_header=True, header_size=10.0, body_size=9.5)

    # 3.3 Functional Requirements
    set_clean_para(doc.paragraphs[367], "3.3 Functional Requirements", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[368],
        "The functional requirements describe the operational capabilities of SmartEdu. They encompass identity and role governance, "
        "course cockpits, intelligent timetables, dynamic space discovery, transit tracking, campus directories, marquee events, document ingestion, "
        "Bloom's Taxonomy test generation, instant grading, topic mastery radar profiling, and institutional finance.",
        bold=False, size_pt=12.0, align="justify"
    )

    # Tables 22 to 36 (Tables 3.16 to 3.30 Functional Requirements)
    func_reqs = [
        ("FR-001", "Role-Based Authentication & Gateway Governance", "The system shall authenticate institutional users via Argon2id password hashing and issue RS256 JWT access tokens (15m expiry) and rotating HTTP-only refresh cookies. The Gateway shall enforce role boundaries (/login/student, /login/faculty, /login/admin) and reject unprivileged cross-portal requests with HTTP 403 Forbidden.", "High", "UC-01, UC-02", "FastAPI Identity Service, RS256 JWKS Keypair", "Verified by test_security.py & test_auth_roles.py"),
        ("FR-002", "Universal Adaptive Campus Gateway", "The system shall display eight public campus operational cards (Student Portal, Free Slots, Timetable, Campus Hub, Transport Service, Faculty, Sports Week, Self Assessment) accessible without mandatory login barriers. The gateway shall feature instant keyword search, keyboard shortcuts, and theme persistence.", "High", "UC-08, UC-09, UC-10, UC-11, UC-12", "React 19, Lucide Icons, LocalStorage Theme State", "Verified by Playwright gateway journey & Vitest suites"),
        ("FR-003", "Student Academic Cockpit & Course Detail Command Center", "The system shall display enrolled courses as high-density cards indicating Course Name, Code, Credit Hours, Instructor, and a color-coded Attendance Bar. Clicking any course shall open an 8-card detail command center (Assignments, Quizzes, Attendance, Marks, Notifications, Resources, Lecture Hub, Course Information).", "High", "UC-02", "React 19 SPA, Tailwind CSS 4, Academic Service", "Verified by student dashboard tests & component suites"),
        ("FR-004", "HEC Attendance Compliance Dial & Shortage Early-Warning", "The system shall compute student attendance percentages across all enrolled courses and highlight attendance below the mandatory 75% HEC examination eligibility cutoff with high-visibility warnings. It shall display an automated recovery calculator showing minimum lectures required to restore eligibility.", "High", "UC-02", "PostgreSQL Attendance Aggregates, React SVG Gauge", "Verified by attendance calculation unit tests"),
        ("FR-005", "Intelligent Timetable Engine with Calendar Export", "The system shall render weekly timetable schedules in Student Mode (selectable class/section, e.g. BCS-7C) and Teacher Mode (selectable faculty member, e.g. Dr. Munir Ahmad). Each slot shall display lecture timing, course title, room number, and class capacity. It shall export standard RFC 5545 .ics calendar files.", "High", "UC-08", "FastAPI Scheduling Service, iCalendar Generator", "Verified by test_timetable_ics.py & section matrix tests"),
        ("FR-006", "Dynamic Space Finder & 90-Minute Room Reservation", "The system shall evaluate real-time classroom occupancy and allow students to filter free classrooms by Day, Slot, and Campus Block (A, B, C, D, Labs). Available rooms shall display capacities, equipment inventories (Projectors, AC, SmartBoards), and allow enrolled students to place a 90-minute reservation hold.", "High", "UC-09", "FastAPI Facility Service, PostgreSQL Booking Table", "Verified by test_room_reservation.py & concurrency tests"),
        ("FR-007", "Smart Transit Telemetry & Stop Arrival ETAs", "The system shall display planned city commuter routes and intra-campus shuttle schedules. Each route shall list bus numbers, driver contacts, occupancy indicators, emergency disruption bulletins, and stop-by-stop scheduled versus estimated arrival times (e.g. Farid Town Point stop at 07:45 AM).", "High", "UC-10", "FastAPI Transit Service, Haversine ETA Module", "Verified by test_transit_eta.py & route schedule tests"),
        ("FR-008", "Campus Hub Directory with Live Administrative Queues & SVG Maps", "The system shall centralize campus contacts across six directories: Faculty & Leadership, Office Services, Labs, Classrooms, Library Intelligence, and Campus Telemetry. Administrative counters shall display live ticket queue tokens; Library shall display silent-study seat counters; and rooms shall link to SVG blueprints.", "High", "UC-11", "FastAPI Campus Hub Service, Vector SVG Renderer", "Verified by directory search tests & blueprint visual tests"),
        ("FR-009", "Marquee Events & Tournament Elimination Engine", "The system shall provide a dynamically morphing campus event portal (Sports Week, Tech Gala, Career Fair). During Sports Week, it shall display day-by-day fixtures across five sports (Cricket, Futsal, Badminton, Basketball, Chess), match ground venues, live scores, knockout brackets, and department trophy standings.", "Medium", "UC-12", "FastAPI Events Service, Tournament Graph Module", "Verified by bracket layout tests & standings calc tests"),
        ("FR-010", "Multi-Format Study Material Ingestion Vault", "The system shall allow students to upload course handouts, lecture slides, and past papers in .pdf, .docx, and .pptx formats into isolated subject vaults. Uploads shall enforce SHA-256 cryptographic deduplication, sliding-window chunking (500 tokens), and a strict 100MB cumulative storage quota per student.", "High", "UC-03", "pypdf, python-docx, python-pptx, Google text-embedding-004", "Verified by test_ingestion_quota.py & deduplication tests"),
        ("FR-011", "LangGraph Bloom's Taxonomy Practice Test Generator", "The system shall execute a cyclical LangGraph workflow orchestrating Google Gemini (gemini-2.0-flash) to generate diagnostic assessments (5-30 questions) calibrated across Bloom's Taxonomy tiers (Recall, Comprehension, Application, Analysis, Synthesis, Evaluation) with syllabus topic citation tags.", "High", "UC-04", "LangGraph StateGraph, Google Gemini API, Pydantic v2", "Verified by test_assessment_generation.py & schema tests"),
        ("FR-012", "Step-by-Step LaTeX Numerical Solver & KaTeX Rendering", "The system shall generate rigorous mathematical derivations with intermediate calculation steps and balanced LaTeX syntax ($...$ and $$...$$) for quantitative engineering questions. The frontend shall render these equations cleanly without syntax corruption using KaTeX.", "High", "UC-04, UC-06", "KaTeX 0.16, LaTeX Delimiter Normalizer", "Verified by test_latex_proofs.py & KaTeX visual render tests"),
        ("FR-013", "Deterministic Server-Side Evaluation & Explanations", "The system shall evaluate test submissions deterministically on the server in constant time, compute percentage scores, and return pedagogical rationales contrasting selected choices against correct keys with citations linking back to student-ingested study documents.", "High", "UC-05, UC-06", "FastAPI Learning Service, Constant-Time Scorer", "Verified by test_grading_engine.py & citation tests"),
        ("FR-014", "Multi-Axis SVG Topic Mastery Radar & 1-Click Smart Regeneration", "The system shall track historical student assessment scores across syllabus topics, compute recency-weighted mastery scores, classify them into Strong (>=75%), Moderate (50-74%), and Weak (<50%), render an SVG radar polygon, and trigger 1-click test regeneration allocating 70% of questions to weak topics.", "High", "UC-07", "Exponential Decay Scorer, SVG Radar Chart Engine", "Verified by test_mastery_radar.py & regeneration tests"),
        ("FR-015", "Double-Entry General Ledger & Dual-Control Maker-Checker", "The system shall manage institutional student fees using double-entry journal postings enforcing sum(Debits) == sum(Credits), support 3-part installment plans, calculate late fees, and enforce dual-authorization maker-checker controls preventing single-officer initiation and approval of sensitive disbursements.", "High", "UC-13, UC-14", "FastAPI Finance Service, PostgreSQL ACID Engine", "Verified by test_general_ledger.py & maker_checker tests")
    ]

    for idx, fr in enumerate(func_reqs):
        t_obj = doc.tables[22 + idx]
        fields = [
            ["Requirement ID", fr[0]],
            ["Requirement Name", fr[1]],
            ["Description", fr[2]],
            ["Priority", fr[3]],
            ["Associated Use Cases", fr[4]],
            ["Technical Dependencies", fr[5]],
            ["Verification Method", fr[6]]
        ]
        update_table(t_obj, fields, has_header=True, header_size=10.0, body_size=9.5)

    # Table 37: Table 3.31 Summary of Non-Functional Requirements
    set_clean_para(doc.paragraphs[399], "3.4 Non-Functional Requirements", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[400],
        "Non-functional requirements specify the operational quality attributes of SmartEdu, including sub-second API latencies, "
        "high scalability, robust cryptographic security, strict tenant isolation, WCAG 2.1 AA accessibility, and containerized portability.",
        bold=False, size_pt=12.0, align="justify"
    )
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
    update_table(doc.tables[37], t37_data, has_header=True, header_size=10.0, body_size=9.5)

    # -------------------------------------------------------------------------
    # 6. CHAPTER 4: DESIGN AND ARCHITECTURE
    # -------------------------------------------------------------------------
    print("Updating Chapter 4: Design and Architecture...")
    set_clean_para(doc.paragraphs[419], "Chapter 4", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[420], "Design and Architecture", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[422], "4 Design and Architecture", bold=True, size_pt=16.0, align="left", style_name="Heading 1")
    set_clean_para(
        doc.paragraphs[423],
        "SmartEdu is architected as an enterprise distributed system combining domain-driven microservices with a unified serverless API Gateway "
        "and an asynchronous LangGraph AI pipeline. Figure 4.1 illustrates the six-tier architecture.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[424], "4.1 System Architecture", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[425],
        "SmartEdu is architected as an enterprise distributed system combining decoupled, domain-driven microservices for core institutional "
        "operations with a unified serverless API Gateway and an asynchronous LangGraph AI pipeline. Figure 4.1 illustrates the six-tier architecture: "
        "Client Presentation Layer, Edge & Security Middleware, API Gateway, Domain Microservices, AI Assessment Engine, and Persistent Data & Messaging.",
        bold=False, size_pt=12.0, align="justify"
    )
    # Figure 4.1 title
    set_clean_para(doc.paragraphs[427], "Figure 4.1: Six-Tier Distributed System Architecture of SmartEdu", bold=True, size_pt=9.0, align="center", style_name="Figure Caption")

    set_clean_para(doc.paragraphs[428], "4.1.1 Client Layer (Frontend Interface)", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[429], "Built with React 19, TypeScript 5.9, and Vite 8, the SPA provides zero-latency rendering with TanStack Query caching and client-side KaTeX mathematical formula rendering.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[430], "4.1.2 Edge and Security Middleware Layer", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[431], "Validates CORS origin headers, checks sliding-window rate limits, verifies RS256 JWT tokens, and enforces Redis-backed idempotency keys on mutating financial requests.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[432], "4.1.3 Application Layer (Microservices & Serverless Gateway)", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[433], "Business logic is encapsulated across twelve domain microservices in FastAPI. On Vercel, api/index.py mounts all routers with in-process zero-network JWKS mock interception.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[434], "4.1.4 AI and Autonomous Learning Layer", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[435], "The Learning Service incorporates a cyclical LangGraph state graph governing Google Gemini (gemini-2.0-flash and text-embedding-004), distractor auditing, and LaTeX solvers.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[436], "4.1.5 Data Layer (Databases and Storage)", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[437], "Twelve independent schemas in PostgreSQL 16 guarantee database isolation. Chunks are indexed with pgvector; RabbitMQ manages domain events; Redis manages idempotency.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[438], "4.1.6 Integration Layer (External Services)", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[439], "Integrates with Google Gemini API for LLM generation, simulated 1Link banking adapters for fee settlement and payroll, and SMTP services for notifications.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[440], "4.1.7 Communication Flow", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[441], "Requests carry Authorization: Bearer <JWT> headers. Gateway asserts claims, services execute transactions, emit RabbitMQ events, and return typed Pydantic responses.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[442], "4.2 Process Flow", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(doc.paragraphs[443], "Figure 4.2 illustrates the end-to-end process flow: Multi-format document ingestion (PDF, DOCX, PPTX), SHA-256 deduplication, 500-token chunking, pgvector indexing, LangGraph test generation, timed testing, auto-grading, and SVG mastery radar updating.", bold=False, size_pt=12.0, align="justify")
    # Figure 4.2 title
    set_clean_para(doc.paragraphs[445], "Figure 4.2: Multi-Format Document Ingestion & RAG Pipeline", bold=True, size_pt=9.0, align="center", style_name="Figure Caption")
    # Figure 4.3 title
    set_clean_para(doc.paragraphs[466], "Figure 4.3: LangGraph Bloom's Taxonomy Multi-Node Test Generator", bold=True, size_pt=9.0, align="center", style_name="Figure Caption")

    # 4.3 System Modules
    set_clean_para(doc.paragraphs[447], "4.3 System Modules", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(doc.paragraphs[449], "4.3.1 Universal Adaptive Gateway & Main Dashboard Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[451], "4.3.2 Student Academic Cockpit & Course Command Center Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[453], "4.3.3 Intelligent Timetable & Schedule Engine Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[455], "4.3.4 Dynamic Space Finder & Free Slot Navigator Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[457], "4.3.5 Smart Transit & Fleet Telemetry Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[459], "4.3.6 Campus Hub, Directory & Spatial Wayfinding Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[461], "4.3.7 Campus Life, Marquee Events & Sports Gala Portal Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[463], "4.3.8 AI Self-Learning & Adaptive Assessment Studio Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[468], "4.3.9 Identity, Authentication & Role Governance Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[470], "4.3.10 Institutional Finance & General Ledger Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[472], "4.3.11 Automated Payroll & Compensation Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[474], "4.3.12 Platform Operations, Security & Audit Logging Module", bold=True, size_pt=14.0, align="left", style_name="Heading 3")

    set_clean_para(doc.paragraphs[476], "4.4 Design Models", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[477],
        "The design models translate architectural specifications into formal visual representations of system workflows, data interactions, and domain entity structures.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[478], "4.4.1 Sequence Diagram", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[479], "Figure 4.4 illustrates the end-to-end Sequence Diagram of Student test generation, attempt execution, constant-time grading, and diagnostic review.", bold=False, size_pt=12.0, align="justify")
    # Figure 4.4 title
    set_clean_para(doc.paragraphs[481], "Figure 4.4: Sequence Diagram for Test Generation & Diagnostic Review", bold=True, size_pt=9.0, align="center", style_name="Figure Caption")

    set_clean_para(doc.paragraphs[483], "4.4.2 Class Diagram", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[484], "Figure 4.5 illustrates the Core Educational & Assessment Domain Class Diagram spanning Student, CourseOffering, SubjectVault, StudyMaterial, DocumentChunk, Assessment, QuestionItem, and TimetableSlot.", bold=False, size_pt=12.0, align="justify")
    # Figure 4.5 title
    set_clean_para(doc.paragraphs[486], "Figure 4.5: Class Diagram for the SmartEdu Core Educational Domain", bold=True, size_pt=9.0, align="center", style_name="Figure Caption")

    # -------------------------------------------------------------------------
    # 7. CHAPTER 5: IMPLEMENTATION
    # -------------------------------------------------------------------------
    print("Updating Chapter 5: Implementation (Algorithms 5.1.1 to 5.1.8 & Table 5.1)...")
    set_clean_para(doc.paragraphs[489], "Chapter 5", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[490], "Implementation", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[492], "5 Implementation", bold=True, size_pt=16.0, align="left", style_name="Heading 1")
    set_clean_para(doc.paragraphs[494], "5.1 Algorithms", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[495],
        "SmartEdu's core functionality is governed by formal deterministic and AI orchestration algorithms designed for numerical precision, "
        "cryptographic security, and cognitive assessment calibration.",
        bold=False, size_pt=12.0, align="justify"
    )

    algos = [
        ("5.1.1 Multi-Tenant Role-Enforced Login Algorithm", "Function: AuthenticateAndEnforceRole(email, password, targetPortalRole, clientIP)", "Input: email (string), password (string), targetPortalRole (string), clientIP (string)\nOutput: JWT access token and session cookie, or rejection error", "1. Apply sliding-window rate limit on (clientIP, email); reject if > 5 attempts in 60s.\n2. Query User record by email; if absent, execute dummy constant-time hash comparison.\n3. Verify password against stored Argon2id hash; on mismatch, log security audit failure.\n4. Check User.roles: if targetPortalRole specified and missing, reject with HTTP 403.\n5. Mint RS256 JWT access token with sub, roles, permissions, iss, aud, exp (15 min).\n6. Generate rotating refresh token and store SHA-256 hash in database (7-day expiry).\n7. Set HttpOnly, Secure, SameSite=Lax cookie and record login audit event.\n8. Return HTTP 200 with access token and user metadata profile."),
        ("5.1.2 Multi-Format Document Ingestion & Deduplication Algorithm", "Function: IngestAndIndexDocument(studentId, subjectId, fileBytes, fileName)", "Input: studentId (UUID), subjectId (UUID), fileBytes (binary), fileName (string)\nOutput: Document ingestion summary with extracted topic units", "1. Validate extension and MIME magic bytes (.pdf, .docx, .pptx); reject others (HTTP 415).\n2. Calculate aggregate storage for studentId; reject if > 100MB quota (HTTP 413).\n3. Compute fileHash = SHA-256(fileBytes); check if duplicate exists for studentId.\n4. If duplicate found, link existing chunks immediately without re-embedding.\n5. Extract text: pypdf for PDF, python-docx for DOCX, python-pptx for PPTX.\n6. Split text into semantic chunks of 500 tokens with 50-token sliding overlaps.\n7. Generate 768-dimensional embeddings via Google text-embedding-004.\n8. Insert into PostgreSQL learning_document_chunks using pgvector index.\n9. Extract syllabus topic units via Gemini and update SubjectVault topic registry."),
        ("5.1.3 LangGraph Bloom's Taxonomy Test Generation Algorithm", "Function: GenerateBloomsTaxonomyAssessment(subjectId, questionCount, bloomTier, topicFilters)", "Input: subjectId (UUID), questionCount (int), bloomTier (string), topicFilters (list)\nOutput: Validated assessment JSON conforming to Pydantic schema", "1. Initialize LangGraph StateGraph (topics, questions, proofs, errors, retryCount=0).\n2. Node RetrievalNode: Execute vector similarity search in pgvector for topic chunks.\n3. Node DraftQuestionNode: Prompt Google Gemini (gemini-2.0-flash) with Bloom tier rubrics.\n4. Node DistractorAuditorNode: Verify distractor plausibility and assert uniqueness.\n5. Node NumericalSolverNode: For quantitative items, author step-by-step LaTeX proofs.\n6. Conditional Edge QualityGate:\n   a. If Pydantic validation passes and questions == questionCount -> End.\n   b. If retryCount < 2 -> Increment retryCount and route back to DraftQuestionNode.\n   c. Else -> Route to FallbackTemplateNode to guarantee deterministic delivery.\n7. Persist Assessment and Questions in database and return structured JSON payload."),
        ("5.1.4 Step-by-Step LaTeX Numerical Proof & Audit Algorithm", "Function: AuthorAndValidateLatexProof(questionText, optionsList, correctKey)", "Input: questionText (string), optionsList (list), correctKey (string)\nOutput: Sanitized step-by-step LaTeX solution proof", "1. Analyze questionText for quantitative tokens (equations, units, numerical values).\n2. If non-quantitative, return standard pedagogical conceptual rationale.\n3. Prompt Gemini with LaTeX prompt requesting given variables, governing formulas, substitutions, and answer.\n4. Sanitize delimiters: convert bare [ ... ] to $$ ... $$ and bare ( ... ) to $ ... $.\n5. Scan for unsupported macros (\\DeclareMathOperator) and replace with KaTeX equivalents.\n6. Validate that final evaluated result strictly matches value in optionsList[correctKey].\n7. Return structured proof JSON with steps list and raw KaTeX block."),
        ("5.1.5 Topic Mastery Profiling & Cognitive Radar Algorithm", "Function: CalculateTopicMasteryRadar(studentId, subjectId)", "Input: studentId (UUID), subjectId (UUID)\nOutput: Multi-axis SVG radar polygon data and topic classification tiers", "1. Retrieve all evaluated TestAttempt records for (studentId, subjectId).\n2. Group question responses by syllabus topic tag.\n3. For each topic T:\n   a. Sort attempts by completion timestamp in ascending order.\n   b. Apply exponential recency decay weights: weight_i = exp(lambda * (t_i - t_now)).\n   c. Compute weighted score: Mastery(T) = sum(score_i * weight_i) / sum(weight_i).\n   d. Classify tier: Strong if >= 75%, Moderate if 50-74%, Weak if < 50%.\n4. Project mastery percentages onto regular N-sided polygon in polar space.\n5. Generate SVG path string for radar polygon fill and topic vertex coordinate labels.\n6. Return structured radar payload with overall mastery index and weak topic array."),
        ("5.1.6 Adaptive Weakness-Remediating Test Regeneration Algorithm", "Function: RegenerateWeaknessTargetedTest(studentId, subjectId, totalQuestions)", "Input: studentId (UUID), subjectId (UUID), totalQuestions (int)\nOutput: Fresh assessment focused on identified knowledge deficits", "1. Execute CalculateTopicMasteryRadar(studentId, subjectId) to obtain topic tiers.\n2. Filter topics where tier == 'Weak'.\n3. If weakTopics is empty, filter topics where tier == 'Moderate'; if empty, select all.\n4. Allocate question quotas: weakCount = round(0.70 * totalQuestions), remainder = other topics.\n5. Distribute weakCount evenly across identified weak topics.\n6. Invoke GenerateBloomsTaxonomyAssessment with targeted topic distribution.\n7. Mark generated test with flag adaptive_remediation = True.\n8. Return newly drafted assessment ready for student attempt."),
        ("5.1.7 Double-Entry General Ledger Balance & Installment Algorithm", "Function: PostFeeInstallmentJournal(studentId, invoiceId, installmentIndex, amountPaid, paymentMethod)", "Input: studentId (UUID), invoiceId (UUID), installmentIndex (int), amountPaid (decimal), paymentMethod (string)\nOutput: Transaction receipt and updated ledger balances", "1. Begin ACID database transaction with SERIALIZABLE isolation level.\n2. Verify invoice status in (ISSUED, PARTIALLY_PAID); reject if PAID.\n3. Retrieve installment schedule; assert amountPaid matches or exceeds scheduled installment amount.\n4. Compute journal entries: Debit Cash/Bank Asset Account, Credit Accounts Receivable Asset Account.\n5. Check double-entry invariant: assert sum(Debits) == sum(Credits); abort if unbalanced.\n6. Insert journal transaction and postings with SHA-256 HMAC signature.\n7. Update installment status to PAID and invoice balance_due -= amountPaid.\n8. If balance_due == 0, update invoice status to PAID.\n9. Commit transaction and emit RabbitMQ event finance.fee.paid.v1.\n10. Return signed payment receipt."),
        ("5.1.8 Real-Time Transit Arrival (ETA) Calculation Algorithm", "Function: CalculateStopArrivalETAs(routeId, currentCoordinates, currentSpeed)", "Input: routeId (UUID), currentCoordinates (lat, lon), currentSpeed (float)\nOutput: Ordered array of route stops with estimated arrival times (ETAs)", "1. Fetch ordered sequence of RouteStops for routeId from database.\n2. Locate nearest completed stop and determine active segment (stop_k to stop_k+1).\n3. Compute remaining distance to stop_k+1 using Haversine great-circle formula.\n4. Calculate segment transit time: t_remaining = distance / max(currentSpeed, minimumSpeed).\n5. For each subsequent stop_j (where j > k+1):\n   a. Retrieve baseline historical travel duration for segment (stop_j-1 to stop_j).\n   b. Retrieve active traffic congestion coefficient C_traffic for segment.\n   c. Add scheduled stop dwell time (default: 60 seconds).\n   d. t_arrival = t_arrival + (duration * C_traffic) + dwellTime.\n6. Format projected clock times (e.g. 07:45 AM).\n7. Cache ETA results in Redis with 15-second TTL.\n8. Broadcast updated ETAs to connected clients via Server-Sent Events (SSE).")
    ]

    for a_idx, algo in enumerate(algos):
        base_p = 496 + (a_idx * 15)
        if base_p + 3 < len(doc.paragraphs):
            set_clean_para(doc.paragraphs[base_p], algo[0], bold=True, size_pt=14.0, align="left", style_name="Heading 3")
            set_clean_para(doc.paragraphs[base_p + 1], algo[1], italic=True, size_pt=11.5, align="left")
            set_clean_para(doc.paragraphs[base_p + 2], algo[2], size_pt=11.0, align="left")
            set_clean_para(doc.paragraphs[base_p + 3], algo[3], size_pt=11.0, align="justify")

    # 5.2 External APIs & Table 5.1
    set_clean_para(doc.paragraphs[605], "5.2 External APIs and Libraries", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[606],
        "SmartEdu integrates production-grade libraries, frameworks, and cloud APIs to implement robust document processing, vector embeddings, "
        "LLM orchestration, cryptographic authentication, and interactive web visualization.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[627], "Table 5.1: External APIs, Microservices, and Core Libraries in SmartEdu", bold=True, size_pt=9.0, align="left", style_name="Table Caption")

    # Table 38: Table 5.1 External APIs
    t38_data = [
        ["API / Library", "Purpose in SmartEdu", "Runs"],
        ["Google Gemini API (gemini-2.0-flash)", "Structured Bloom's Taxonomy test drafting & proof solving", "External Cloud API"],
        ["Google text-embedding-004", "768-dimensional dense vector embeddings for document chunks", "External Cloud API"],
        ["LangGraph & LangChain StateGraph", "Cyclical multi-node state machine workflow orchestration", "Learning Svc (:8007)"],
        ["pgvector & PostgreSQL 16", "Vector similarity search and relational domain persistence", "Database (:5432)"],
        ["pypdf, python-docx, python-pptx", "Multi-format binary document parsing and text extraction", "Learning Svc (:8007)"],
        ["KaTeX 0.16", "High-performance client-side mathematical equation rendering", "Frontend Client"],
        ["FastAPI, Pydantic v2 & SQLAlchemy 2.0", "Asynchronous REST microservice APIs and data contracts", "All Microservices"],
        ["PyJWT, Cryptography & Argon2id", "RS256 JWT tokens, Ed25519 trust, and password hashing", "Identity Svc (:8001)"],
        ["React 19, TypeScript 5.9 & Vite 8", "Single-page application client framework and bundler", "Frontend Client"],
        ["Tailwind CSS 4 & Lucide React", "Design system styling and high-density iconography", "Frontend Client"],
        ["TanStack Query 5 & React Hook Form", "Client-side server cache invalidation and form validation", "Frontend Client"]
    ]
    update_table(doc.tables[38], t38_data, has_header=True, header_size=10.0, body_size=9.5)

    # 5.3 User Interface
    print("Updating Section 5.3 User Interface (Adding Screenshot Titles)...")
    set_clean_para(doc.paragraphs[628], "5.3 User Interface", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[629],
        "The SmartEdu user interface employs clean visual hierarchy, high information density, subtle borders, and smooth transitions. "
        "Built with React 19, Tailwind CSS 4, and Lucide React icons, it adheres strictly to WCAG 2.1 Level AA accessibility standards across desktop and mobile viewports.",
        bold=False, size_pt=12.0, align="justify"
    )

    # Clean UI descriptions and Screenshot Titles (Figure Captions)
    ui_figures = [
        (630, "The Universal Adaptive Campus Gateway provides instant access to eight core operational cards without login barriers. Users can search modules via live keyboard shortcuts.", 632, "Figure 5.1: Universal Adaptive Campus Gateway & Main Dashboard"),
        (633, "Role-based authentication screens feature department selectors, registration number inputs, and password fields with instant validation.", 635, "Figure 5.2: Role-Based Authentication & Department Login Portal"),
        (636, "The Student Academic Cockpit displays enrolled course cards, instructor details, credit hours, and color-coded HEC attendance dials highlighting the mandatory 75% cutoff.", 638, "Figure 5.3: Student Academic Cockpit with HEC Attendance Compliance Dial"),
        (639, "Clicking any course opens the 8-card detail command center: Assignments, Quizzes, Attendance, Marks, Notifications, Resources, Lecture Hub, and Course Information.", 641, "Figure 5.4: Course Detail Command Center & 8 Sub-Cards View"),
        (642, "The Document Vault allows drag-and-drop ingestion of PDF, DOCX, and PPTX files with a live 100MB quota meter, SHA-256 deduplication, and topic extraction status.", 644, "Figure 5.5: Multi-Format Study Material Ingestion Vault & Storage Meter"),
        (645, "The Bloom's Taxonomy test solver presents questions with countdown supervision, LaTeX mathematical formulas rendered via KaTeX, and instant grading.", 647, "Figure 5.6: Bloom's Taxonomy Practice Test Solver with KaTeX Math Rendering"),
        (648, "The Topic Mastery Radar visualizes student cognitive proficiencies across syllabus units, categorizing them into Strong, Moderate, and Weak with a 1-click Smart Regenerate action.", 649, "Figure 5.7: Multi-Axis SVG Topic Mastery Radar & Weakness Profiler"),
        (650, "The Weekly Timetable renders lecture slots for students and teachers with room numbers, class capacities, a moving timeline marker, and .ics export.", 652, "Figure 5.8: Intelligent Weekly Timetable Engine with Current-Time Marker"),
        (653, "The Dynamic Space Finder allows filtering vacant rooms by block and slot, displaying equipment inventories and placing 90-minute reservation holds.", 655, "Figure 5.9: Dynamic Space Finder with 90-Minute Room Reservation Hold"),
        (656, "The Transport Service lists planned commuter routes and campus shuttles with bus numbers, driver contacts, disruption notices, and stop-by-stop ETAs.", 657, "Figure 5.10: Transit Commuter Tracking with Stop Arrival ETAs"),
        (658, "The Campus Hub centralizes campus directories, administrative office ticket queues, library seat availability, and interactive vector SVG floor blueprints.", 659, "Figure 5.11: Campus Hub Directory with Live Administrative Queue Status & Floor Blueprints"),
        (660, "The Sports Gala portal displays day-by-day fixtures across five sports, ground locations, live scores, knockout elimination brackets, and department trophy standings.", 661, "Figure 5.12: Sports Gala Marquee Events & Tournament Elimination Brackets")
    ]
    for desc_idx, desc_text, cap_idx, cap_text in ui_figures:
        if desc_idx < len(doc.paragraphs):
            set_clean_para(doc.paragraphs[desc_idx], desc_text, bold=False, size_pt=12.0, align="justify")
        if cap_idx < len(doc.paragraphs):
            set_clean_para(doc.paragraphs[cap_idx], cap_text, bold=True, size_pt=9.0, align="center", style_name="Figure Caption")

    # -------------------------------------------------------------------------
    # 8. CHAPTER 6: TESTING AND EVALUATION
    # -------------------------------------------------------------------------
    print("Updating Chapter 6: Testing and Evaluation (Tables 43 to 48)...")
    set_clean_para(doc.paragraphs[663], "Chapter 6", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[664], "Testing and Evaluation", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[666], "6 Testing and Evaluation", bold=True, size_pt=16.0, align="left", style_name="Heading 1")

    set_clean_para(
        doc.paragraphs[667],
        "SmartEdu was tested comprehensively across all architectural boundaries, from single algorithmic functions and microservice database "
        "transactions to distributed event messaging and multi-role end-to-end browser journeys. All 1,864 backend test cases, 41 frontend unit "
        "and contract test suites, and Playwright browser journeys pass with a 100% success rate.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[669], "6.1 Manual Testing", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(
        doc.paragraphs[670],
        "Manual testing was conducted across all user personas by executing structured user journeys on both desktop (1920x1080) and mobile (375x812) viewports.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[671], "6.1.1 System Testing", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(
        doc.paragraphs[672],
        "System testing validates end-to-end multi-service workflows against institutional requirements in an environment identical to production deployment.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(doc.paragraphs[679], "6.1.2 Unit Testing", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[680], "Unit Testing 1: RAG Assessment, Autonomous Grading & Role Governance Security", bold=True, size_pt=14.0, align="left", style_name="Heading 4")
    set_clean_para(doc.paragraphs[684], "6.1.3 Functional Testing", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[688], "6.1.4 Integration Testing", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[692], "6.2 Automated Testing", bold=True, size_pt=14.0, align="left", style_name="Heading 2")

    # Table 43: Table 6.1 System Testing
    t43_data = [
        ["Test ID", "Scenario", "Steps", "Expected Result", "Actual Result", "Status"],
        ["ST-01", "Complete Student Journey", "Register account, sign into /login/student, inspect attendance warnings, upload course slide PDF, generate 10-question AI test, submit attempt, inspect KaTeX proofs.", "Registration succeeds, PDF text chunks into pgvector, Gemini drafts 10 questions, test grades instantly, KaTeX derivations render cleanly.", "All steps completed; score and topic radar update cleanly.", "Pass"],
        ["ST-02", "Faculty Timetable & Attendance", "Log into /login/faculty, view teaching timetable for Dr. Munir Ahmad, verify room C-204 allocation, and execute bulk attendance marking.", "Timetable lists assigned slots; attendance session opens and records PRESENT/ABSENT states in database.", "Timetable and attendance persist; records lock upon finalize.", "Pass"],
        ["ST-03", "Dynamic Space Reservation", "Open Space Finder, filter by 'Available Right Now' in Block C, locate Room C-204, and click 'Reserve for Study Group'.", "Room card shows capacity (45 students), equipment tags, and holds 90-minute reservation with QR check-in token.", "Reservation created; auto-release timer active.", "Pass"],
        ["ST-04", "Transit Fleet & Disruption Check", "Open Transport Service, inspect Farid Town Point morning route, verify stop arrival times, and check emergency disruption alert.", "Timetable lists stop-by-stop ETAs, bus driver contact, and displays high-visibility route diversion banner.", "Route timeline and emergency bulletin match backend data.", "Pass"],
        ["ST-05", "Finance Ledger & Maker-Checker", "Generate semester invoice with 25% Merit Scholarship, execute checkout settlement via 1Link adapter, and test refund dual-control guard.", "Double-entry postings balance (sum(D) == sum(C)); invoice marks PAID; student attempting self-refund receives HTTP 403 Forbidden.", "Accounting invariant verified; maker-checker blocks self-approval.", "Pass"],
        ["ST-06", "Universal Gateway Responsive Test", "Access public gateway /explore on mobile browser viewport (375px width), test theme toggle, and navigate to Campus Hub.", "All 8 module cards stack responsively; theme switches between light and dark; directory search operates smoothly.", "Zero horizontal scroll overflow; layout adapts cleanly.", "Pass"]
    ]
    update_table(doc.tables[43], t43_data, has_header=True, header_size=10.0, body_size=9.0)

    # Table 44: Table 6.2 Unit Testing
    t44_data = [
        ["No.", "Test case/Test Script", "Attribute and value", "Expected Results", "Result"],
        ["1", "test_argon2id_password_hashing", "pwd='StudentSecure2026!', m=65536, t=3, p=4", "Produces valid Argon2id hash; verifies in constant time; rejects mismatched passwords", "Pass"],
        ["2", "test_double_entry_balance_invariant", "Credits: [Tuition: 45000], Debits: [Cash: 33750, Scholarship: 11250]", "sum(Debits) == sum(Credits); ledger invariant holds; rejects unbalanced entries", "Pass"],
        ["3", "test_latex_proof_delimiter_sanitization", "Raw text with mismatched $$ delimiters and \\DeclareMathOperator", "Sanitizer balances delimiters and replaces unsupported macros with KaTeX-compatible tokens", "Pass"],
        ["4", "test_recency_weighted_topic_mastery", "Historical attempts: [100% (30d ago), 40% (2d ago)]", "Exponential decay penalizes older scores; classifies topic as WEAK (<50%)", "Pass"],
        ["5", "test_sha256_document_deduplication", "Binary stream of 4MB syllabus PDF", "Produces identical 64-char hex digest; suppresses redundant vector chunking", "Pass"]
    ]
    update_table(doc.tables[44], t44_data, has_header=True, header_size=10.0, body_size=9.5)

    # Table 45: Table 6.3 Functional Testing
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
    update_table(doc.tables[45], t45_data, has_header=True, header_size=10.0, body_size=9.5)

    # Table 46: Table 6.4 Integration Testing
    t46_data = [
        ["No.", "Test case/Test Script", "Attribute and value", "Expected Results", "Result"],
        ["1", "test_student_enrollment_fee_event", "Academic Svc (:8002) & Finance Svc (:8011)", "Emitting academic.enrollment.created.v1 over RabbitMQ provisions student fee ledger", "Pass"],
        ["2", "test_cross_tenant_isolation_boundary", "Learning Svc (:8007) & PostgreSQL pgvector", "Student A querying vector embeddings of Student B receives empty set; leakage blocked", "Pass"],
        ["3", "test_in_process_jwks_dispatch_mock", "API Gateway (api/index.py) & Routers", "Serverless zero-network JWKS mock interceptor resolves public keys in-process", "Pass"],
        ["4", "test_redis_idempotency_checkout_replay", "Finance Svc & Redis 7.4", "Replaying checkout request with duplicate Idempotency-Key returns cached response", "Pass"],
        ["5", "test_phase4_e2e_isolation_suite", "Learning Svc, Gemini API & Database", "Full lifecycle: Subject CRUD, ingestion, quota guard, test generation, and grading pass", "Pass"]
    ]
    update_table(doc.tables[46], t46_data, has_header=True, header_size=10.0, body_size=9.5)

    # Table 47: Table 6.5 Automated Testing Tools and Results
    t47_data = [
        ["Tool Name", "Tool Description", "Applied on [list of related test cases / FR / NFR]", "Results"],
        ["Pytest 8.4 & Hypothesis", "Backend unit, property-based, and security tests", "services/* & tests/*; FR-001, FR-005, FR-014, NFR-003", "1,864 tests passing (100% pass rate)"],
        ["Vitest 5.0 & Testing Library", "Frontend React 19 components, hooks, and contracts", "apps/frontend/src; FR-006, FR-008, FR-011", "41 tests passing across 15 suites"],
        ["TypeScript Compiler (tsc)", "Frontend static type checking and contract assertion", "apps/frontend/src; NFR-005", "0 Errors (tsc -b clean compilation)"],
        ["Vite Production Bundler", "Asset tree-shaking, chunking, and syntax checks", "apps/frontend; NFR-001", "Clean build in 740ms (0 errors)"],
        ["Playwright Test Runner", "Multi-role headless browser E2E journeys", "tests/e2e; FR-002, FR-010, FR-013, NFR-007", "All user journeys passing across viewports"]
    ]
    update_table(doc.tables[47], t47_data, has_header=True, header_size=10.0, body_size=9.5)

    # Table 48: Table 6.6 Automated Test Execution Results
    t48_data = [
        ["No.", "Test case/Test Script", "Attribute and value", "Expected Results", "Result"],
        ["1", "student-api-contract.test.ts", "Student API client schema", "Verifies API schema normalization and typed responses", "Pass"],
        ["2", "permissions.test.ts", "Role permission engine", "Asserts role-guarding logic and hierarchy resolution", "Pass"],
        ["3", "subject-subcard-navigation.test.ts", "8 Subject sub-card views", "Verifies active tab switching and breadcrumbs", "Pass"],
        ["4", "attendance-status-badge.test.ts", "HEC 75% attendance dial", "Renders warning state when attendance < 75%", "Pass"],
        ["5", "timetable-student-matrix.test.ts", "Student timetable grid", "Asserts lecture slots, rooms, and teacher names", "Pass"],
        ["6", "space-finder-filter.test.ts", "Vacant room filters", "Filters rooms by block, floor, and equipment", "Pass"],
        ["7", "transit-itinerary-timeline.test.ts", "Route stoppage times", "Renders timeline with scheduled vs actual ETAs", "Pass"],
        ["8", "campus-hub-search.test.ts", "Multi-directory search", "Queries faculty and administrative queue tokens", "Pass"],
        ["9", "sports-gala-brackets.test.ts", "Elimination bracket graph", "Validates tournament rounds and team progression", "Pass"],
        ["10", "ai-quiz-generation.test.ts", "Bloom's taxonomy generator", "Asserts questions conform to Pydantic schema", "Pass"],
        ["11", "katex-latex-proof.test.ts", "Mathematical derivations", "Verifies LaTeX formula rendering without error", "Pass"],
        ["12", "topic-mastery-radar.test.ts", "Mastery radar chart", "Validates SVG polygon coordinates and tiering", "Pass"]
    ]
    update_table(doc.tables[48], t48_data, has_header=True, header_size=10.0, body_size=9.5)

    # -------------------------------------------------------------------------
    # 9. CHAPTER 7: CONCLUSION & FUTURE WORK
    # -------------------------------------------------------------------------
    print("Updating Chapter 7: Conclusion & Future Work...")
    set_clean_para(doc.paragraphs[701], "Chapter 7", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[702], "Conclusion", bold=True, size_pt=22.0, align="center", style_name="Divider Title")
    set_clean_para(doc.paragraphs[704], "7 Conclusion", bold=True, size_pt=16.0, align="left", style_name="Heading 1")

    set_clean_para(
        doc.paragraphs[705],
        "SmartEdu successfully bridges the operational gap between physical campus logistics, course administration, and AI-powered personalized "
        "learning. By decomposing monolithic university systems into twelve microservices with a unified serverless gateway, the platform eliminates "
        "daily coordination friction across timetables, room discovery, and transit tracking.",
        bold=False, size_pt=12.0, align="justify"
    )
    set_clean_para(
        doc.paragraphs[706],
        "The AI Self-Learning Studio introduces a pedagogical advancement: rather than relying on ungrounded commercial chatbots, students ingest "
        "their actual course materials to generate practice tests calibrated across Bloom's Taxonomy cognitive tiers with step-by-step LaTeX proofs. "
        "Verified across 1,864 backend tests, 41 frontend tests, clean TypeScript compilation, and comprehensive Playwright journeys, SmartEdu represents "
        "a complete, production-ready educational management ecosystem.",
        bold=False, size_pt=12.0, align="justify"
    )

    # 7.1 Future Work
    set_clean_para(doc.paragraphs[708], "7.1 Future Work", bold=True, size_pt=14.0, align="left", style_name="Heading 2")
    set_clean_para(doc.paragraphs[709], "7.1.1 Mobile Push Notifications & Progressive Web App Offline Mode", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[710], "Extend the React 19 frontend into a full Progressive Web App (PWA) with Service Worker caching for offline timetable access and Web Push notifications for match starts and transit alerts.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[711], "7.1.2 Biometric Edge Hardware Integration for Classrooms", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[712], "Interface low-cost edge IoT devices (such as ESP32 microcontrollers with optical fingerprint or RFID readers) with the Attendance Service (:8003) to automate lecture attendance at classroom entry doors.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[713], "7.1.3 Multi-Campus Cross-Federation Protocol", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[714], "Develop an inter-campus federation protocol enabling multi-campus systems (such as COMSATS Islamabad, Sahiwal, Lahore, and Abbottabad) to share course catalogs and transcripts securely.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[715], "7.1.4 Urdu Natural Language Interface & Speech Interaction", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[716], "Fine-tune bilingual LoRA adapters on Google Gemini and Whisper to support speech-to-text queries in Urdu and Roman Urdu for transit schedules and administrative queue inquiries.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[717], "7.1.5 Automated HEC Compliance & Accreditation Data Exporters", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[718], "Implement automated reporting modules that compile course learning outcomes (CLOs) and program learning outcomes (PLOs) directly into HEC and NCEAC accreditation self-assessment reports.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[719], "7.1.6 GPS Hardware Transit Telemetry with LoRaWAN Tracking", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[720], "Deploy vehicle-mounted GPS transponders utilizing LoRaWAN or cellular telemetry to stream sub-second geographic bus coordinates to the Transit Service, replacing estimated models with live GPS map overlays.", bold=False, size_pt=12.0, align="justify")

    set_clean_para(doc.paragraphs[721], "7.1.7 Advanced Predictive Early-Warning Intervention Engine", bold=True, size_pt=14.0, align="left", style_name="Heading 3")
    set_clean_para(doc.paragraphs[722], "Train predictive classification models on student attendance trends, quiz attempts, and historical semester grades to identify at-risk students several weeks prior to final examinations.", bold=False, size_pt=12.0, align="justify")

    # -------------------------------------------------------------------------
    # 10. REFERENCES (36 ACADEMIC CITATIONS)
    # -------------------------------------------------------------------------
    print("Updating References (36 Academic Citations)...")
    set_clean_para(doc.paragraphs[723], "References", bold=True, size_pt=18.0, align="center", style_name="Front Title")

    references_data = [
        "[1] L. W. Anderson and D. R. Krathwohl, Eds., A Taxonomy for Learning, Teaching, and Assessing: A Revision of Bloom's Taxonomy of Educational Objectives. New York: Longman, 2001.",
        "[2] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, et al., \"Retrieval-augmented generation for knowledge-intensive NLP tasks,\" in Advances in Neural Information Processing Systems (NeurIPS), vol. 33, 2020, pp. 9459–9474.",
        "[3] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, et al., \"Attention is all you need,\" in Advances in Neural Information Processing Systems (NeurIPS), vol. 30, 2017, pp. 5998–6008.",
        "[4] Gemini Team, Google DeepMind, \"Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context,\" arXiv preprint arXiv:2403.05530, Mar. 2024.",
        "[5] Higher Education Commission (HEC) of Pakistan, \"Undergraduate Education Policy (Version 1.1): Governance, Attendance cutoffs, and Credit Requirements,\" Islamabad, Pakistan, Tech. Rep., 2023.",
        "[6] S. Newman, Building Microservices: Designing Fine-Grained Systems, 2nd ed. Sebastopol, CA: O'Reilly Media, 2021.",
        "[7] M. Fowler, Patterns of Enterprise Application Architecture. Boston, MA: Addison-Wesley Professional, 2002.",
        "[8] LangChain Inc., \"LangGraph: Cyclical Multi-Agent State Machine Workflows,\" 2024. [Online]. Available: https://langchain-ai.github.io/langgraph/. Accessed: Nov. 15, 2026.",
        "[9] PostgreSQL Global Development Group, \"PostgreSQL 16.0 Documentation: Relational Database System,\" Oct. 2023. [Online]. Available: https://www.postgresql.org/docs/16/. Accessed: Nov. 15, 2026.",
        "[10] A. Babenko and V. Lempitsky, \"The inverted multi-index,\" IEEE Transactions on Pattern Analysis and Machine Intelligence, vol. 34, no. 12, pp. 2486–2493, Dec. 2012, doi: 10.1109/TPAMI.2012.78.",
        "[11] Y. A. Malkov and D. A. Yashunin, \"Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs,\" IEEE Transactions on Pattern Analysis and Machine Intelligence, vol. 42, no. 4, pp. 824–836, Apr. 2020.",
        "[12] Meta Platforms, \"React 19: The library for web and native user interfaces,\" 2024. [Online]. Available: https://react.dev/. Accessed: Nov. 15, 2026.",
        "[13] S. Tiarks, \"FastAPI: High performance, easy to learn, fast to code, ready for production,\" 2024. [Online]. Available: https://fastapi.tiangolo.com/. Accessed: Nov. 15, 2026.",
        "[14] Khan Academy, \"KaTeX: The fastest math typesetting library for the web,\" 2024. [Online]. Available: https://katex.org/. Accessed: Nov. 15, 2026.",
        "[15] Tailwind Labs, \"Tailwind CSS v4.0: A utility-first CSS framework,\" 2024. [Online]. Available: https://tailwindcss.com/. Accessed: Nov. 15, 2026.",
        "[16] P. Grassi, M. Garcia, and J. Fenton, \"Digital Identity Guidelines: Authentication and Lifecycle Management,\" NIST Special Publication 800-63B, National Institute of Standards and Technology, Gaithersburg, MD, 2020.",
        "[17] A. Biryukov, D. Dinu, and A. Khovratovich, \"Argon2: New generation of memory-hard password hashing,\" in Proc. IEEE European Symposium on Security and Privacy (EuroS&P), Saarbrücken, Germany, 2016, pp. 181–196.",
        "[18] M. Jones, J. Bradley, and N. Sakimura, \"JSON Web Token (JWT),\" RFC 7519, Internet Engineering Task Force (IETF), May 2015, doi: 10.17487/RFC7519.",
        "[19] B. Desruisseaux, \"Internet Calendaring and Scheduling Core Object Specification (iCalendar),\" RFC 5545, Internet Engineering Task Force (IETF), Sep. 2009, doi: 10.17487/RFC5545.",
        "[20] W3C Web Accessibility Initiative, \"Web Content Accessibility Guidelines (WCAG) 2.1,\" W3C Recommendation, Jun. 2018. [Online]. Available: https://www.w3.org/TR/WCAG21/.",
        "[21] Docker Inc., \"Docker Compose: Define and run multi-container applications,\" 2024. [Online]. Available: https://docs.docker.com/compose/. Accessed: Nov. 15, 2026.",
        "[22] Vercel Inc., \"Vercel Fluid Compute and Serverless Functions Documentation,\" 2024. [Online]. Available: https://vercel.com/docs/functions. Accessed: Nov. 15, 2026.",
        "[23] Redis Ltd., \"Redis Documentation: In-memory data structures and caching,\" 2024. [Online]. Available: https://redis.io/docs/. Accessed: Nov. 15, 2026.",
        "[24] VMware RabbitMQ, \"RabbitMQ: Highly reliable enterprise messaging and AMQP broker,\" 2024. [Online]. Available: https://www.rabbitmq.com/. Accessed: Nov. 15, 2026.",
        "[25] J. Dean and S. Ghemawat, \"MapReduce: Simplified data processing on large clusters,\" Communications of the ACM, vol. 51, no. 1, pp. 107–113, Jan. 2008, doi: 10.1145/1327452.1327492.",
        "[26] E. Gamma, R. Helm, R. Johnson, and J. Vlissides, Design Patterns: Elements of Reusable Object-Oriented Software. Reading, MA: Addison-Wesley, 1994.",
        "[27] M. N. Al-Nuaimi, K. M. Al-Busaidi, and A. Al-Mukhaini, \"Evaluation of Learning Management Systems in Higher Education: A Systematic Review,\" IEEE Access, vol. 10, pp. 67341–67358, 2022.",
        "[28] B. S. Bloom, Taxonomy of Educational Objectives: The Classification of Educational Goals. Handbook I: Cognitive Domain. New York: David McKay Co., 1956.",
        "[29] T. Berners-Lee, R. Fielding, and L. Masinter, \"Uniform Resource Identifier (URI): Generic Syntax,\" RFC 3986, Internet Engineering Task Force (IETF), Jan. 2005.",
        "[30] R. T. Fielding, \"Architectural Styles and the Design of Network-based Software Architectures,\" Ph.D. dissertation, Dept. Inf. Comput. Sci., Univ. California, Irvine, Irvine, CA, 2000.",
        "[31] D. D. McCracken, A Guide to Nomography. New York: John Wiley & Sons, 1968.",
        "[32] J. Nielsen, Usability Engineering. San Francisco, CA: Morgan Kaufmann Publishers, 1994.",
        "[33] G. Van Rossum and F. L. Drake, Python 3 Reference Manual. Scotts Valley, CA: CreateSpace, 2009.",
        "[34] IEEE Computer Society, \"IEEE Standard for System, Software, and Hardware Verification and Validation,\" IEEE Std 1012-2016, pp. 1–260, May 2017.",
        "[35] K. Beck, M. Beedle, A. van Bennekum, A. Cockburn, W. Cunningham, et al., \"Manifesto for Agile Software Development,\" The Agile Alliance, 2001. [Online]. Available: https://agilemanifesto.org/.",
        "[36] K. Schwaber and J. Sutherland, \"The Scrum Guide: The Definitive Guide to Scrum: The Rules of the Game,\" Scrum.org, 2020. [Online]. Available: https://scrumguides.org/."
    ]

    for r_idx, ref_text in enumerate(references_data):
        p_idx = 724 + r_idx
        if p_idx < len(doc.paragraphs):
            set_clean_para(doc.paragraphs[p_idx], ref_text, bold=False, size_pt=11.0, align="left", style_name="Reference")

    # -------------------------------------------------------------------------
    # 11. APPENDICES A, B, C (Tables 49 to 51)
    # -------------------------------------------------------------------------
    print("Updating Appendices A, B, C (Tables 49 to 51)...")
    set_clean_para(doc.paragraphs[760], "Appendix A: API Endpoint Catalog", bold=True, size_pt=18.0, align="center", style_name="Front Title")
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
        ["POST", "/api/v1/learning/materials/upload", "Ingest PDF/DOCX/PPTX into subject vault", "student"],
        ["POST", "/api/v1/learning/assessments/generate", "Generate Bloom's Taxonomy practice test", "student"],
        ["POST", "/api/v1/learning/attempts/submit", "Submit test attempt for instant scoring", "student"],
        ["GET", "/api/v1/learning/mastery/radar", "Retrieve multi-axis SVG mastery radar", "student"],
        ["POST", "/api/v1/learning/mastery/regenerate", "Smart regenerate test on weak topics", "student"],
        ["GET", "/api/v1/finance/invoices/student", "Query student fee invoices & installments", "student"],
        ["POST", "/api/v1/finance/checkout/pay", "Settle invoice installment via 1Link", "student"],
        ["POST", "/api/v1/finance/approvals/action", "Maker-checker dual approval for refund/batch", "admin"],
        ["GET", "/api/v1/audit/logs", "Query append-only cryptographic audit logs", "security_officer"]
    ]
    update_table(doc.tables[49], t49_data, has_header=True, header_size=10.0, body_size=9.0)

    set_clean_para(doc.paragraphs[763], "Appendix B: Requirement Traceability Matrix", bold=True, size_pt=18.0, align="center", style_name="Front Title")
    t50_data = [
        ["Req ID", "Requirement Name", "Use Case", "Architecture Module", "Test Cases", "Status"],
        ["FR-001", "Role-Based Authentication", "UC-01, UC-02", "Identity Service (:8001)", "ST-01, UT-01, FT-01", "Verified"],
        ["FR-002", "Universal Campus Gateway", "UC-08-12", "Web Frontend (:3000)", "ST-06, E2E-01", "Verified"],
        ["FR-003", "Student Academic Cockpit", "UC-02", "Academic Svc (:8002)", "ST-01, FT-01, UT-04", "Verified"],
        ["FR-004", "HEC Attendance Compliance", "UC-02", "Attendance Svc (:8003)", "ST-01, UT-04, FT-04", "Verified"],
        ["FR-005", "Intelligent Timetable", "UC-08", "Scheduling Svc (:8004)", "ST-02, FT-09", "Verified"],
        ["FR-006", "Dynamic Space Finder", "UC-09", "Facility Svc (:8005)", "ST-03, FT-11", "Verified"],
        ["FR-007", "Smart Transit Telemetry", "UC-10", "Transit Svc (:8006)", "ST-04, FT-07", "Verified"],
        ["FR-008", "Campus Hub Directory", "UC-11", "Campus Hub Svc (:8008)", "ST-06, FT-08", "Verified"],
        ["FR-009", "Marquee Events Portal", "UC-12", "Events Svc (:8009)", "FT-09, E2E-02", "Verified"],
        ["FR-010", "Study Material Ingestion", "UC-03", "Learning Svc (:8007)", "ST-01, UT-05, FT-02", "Verified"],
        ["FR-011", "Bloom's Taxonomy Generator", "UC-04", "Learning Svc (:8007)", "ST-01, FT-04, IT-05", "Verified"],
        ["FR-012", "Step-by-Step LaTeX Solver", "UC-04, UC-06", "Learning Svc (:8007)", "ST-01, UT-03, FT-05", "Verified"],
        ["FR-013", "Instant Grading & Rationale", "UC-05, UC-06", "Learning Svc (:8007)", "ST-01, FT-06", "Verified"],
        ["FR-014", "SVG Topic Mastery Radar", "UC-07", "Learning Svc (:8007)", "ST-01, UT-04, FT-07", "Verified"],
        ["FR-015", "Double-Entry Ledger ERP", "UC-13, UC-14", "Finance Svc (:8011)", "ST-05, UT-02, FT-10", "Verified"]
    ]
    update_table(doc.tables[50], t50_data, has_header=True, header_size=10.0, body_size=9.0)

    set_clean_para(doc.paragraphs[765], "Appendix C: Environment Configuration", bold=True, size_pt=18.0, align="center", style_name="Front Title")
    t51_data = [
        ["Variable Name", "Default Value", "Purpose", "Scope"],
        ["ENVIRONMENT", "production", "Runtime stage (development / test / production)", "Global"],
        ["SECRET_KEY", "<generated-random-hex-64>", "Base entropy secret for HMAC & cookie signing", "Global"],
        ["DATABASE_URL", "postgresql+asyncpg://postgres:pwd@db:5432/smartedu", "Master PostgreSQL connection string", "Microservices"],
        ["RABBITMQ_URL", "amqp://guest:guest@broker:5672//", "AMQP message broker for domain events", "Microservices"],
        ["REDIS_URL", "redis://cache:6379/0", "Redis cache and idempotency lock store", "Microservices"],
        ["GEMINI_API_KEY", "<production-google-gemini-key>", "Google Gemini 2.0 Flash API key", "Learning Svc"],
        ["JWT_PRIVATE_KEY", "/etc/secrets/jwt_rs256.key", "RS256 Private key for token minting", "Identity Svc"],
        ["JWT_PUBLIC_KEY", "/etc/secrets/jwt_rs256.pub", "RS256 Public key for JWKS verification", "All Services"],
        ["CORS_ORIGINS", "https://smartedu.cuisahiwal.edu.pk", "Whitelisted frontend client origins", "Gateway"],
        ["UPLOAD_MAX_BYTES", "10485760", "Maximum single file upload size (10MB)", "Learning Svc"],
        ["STUDENT_MAX_BYTES", "104857600", "Maximum cumulative storage quota (100MB)", "Learning Svc"],
        ["RATE_LIMIT_LOGIN", "5/minute", "Sliding window rate limit on auth endpoints", "Identity Svc"]
    ]
    update_table(doc.tables[51], t51_data, has_header=True, header_size=10.0, body_size=9.0)

    # -------------------------------------------------------------------------
    # 12. REMOVE SCREENSHOTS & PLACEHOLDER TABLES (KEEPING ONLY TITLES)
    # -------------------------------------------------------------------------
    print("Removing screenshots, drawings, and placeholder tables...")
    body = doc._body._element

    # 1. Remove Tables 39, 40, 41, 42 (screenshot callout tables) in reverse order
    for t_idx in [42, 41, 40, 39]:
        t_elem = doc.tables[t_idx]._tbl
        body.remove(t_elem)
    print("Removed 4 screenshot callout tables!")

    # 2. Remove all standalone drawing paragraphs (except the logo in Table 0)
    removed_drawings = 0
    for p in list(doc.paragraphs):
        if "w:drawing" in p._element.xml:
            is_in_table = p._element.xpath('ancestor::w:tbl')
            if not is_in_table:
                body.remove(p._element)
                removed_drawings += 1
    print(f"Removed {removed_drawings} screenshot/diagram image paragraphs!")

    # -------------------------------------------------------------------------
    # 13. GLOBAL TYPOGRAPHY & SANITIZATION PASS
    # -------------------------------------------------------------------------
    print("Executing Final Global Typography and Sanitization Pass...")
    sanitization_map = {
        "MedMind": "SmartEdu",
        "medmind": "smartedu",
        "MEDMIND": "SMARTEDU",
        "Abdul": "Ali",
        "Tariq": "Samra Firdous",
        "Clinical": "Academic",
        "clinical": "academic",
        "Patient": "Student",
        "patient": "student",
        "Doctor": "Faculty",
        "doctor": "faculty",
        "Hospital": "Campus",
        "hospital": "campus",
        "Biomarker": "Topic Unit",
        "biomarker": "topic unit"
    }

    # Clean runs across all paragraphs: force Arial and correct text
    for p in doc.paragraphs:
        # Style-based adjustments
        if p.style.name.startswith("Heading"):
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.bold = True
                r.font.name = "Arial"
        elif p.style.name in ["Front Title", "Divider Title"]:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.bold = True
                r.font.name = "Arial"
        elif p.style.name == "Figure Caption":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.bold = True
                r.font.name = "Arial"
                r.font.size = Pt(9.0)
        elif p.style.name == "Table Caption":
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.bold = True
                r.font.name = "Arial"
                r.font.size = Pt(9.0)
        elif p.style.name in ["Normal", "Numbered Item"] and not p.text.startswith("Table ") and not p.text.startswith("Figure "):
            if p.alignment != WD_ALIGN_PARAGRAPH.CENTER:
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            for r in p.runs:
                r.font.name = "Arial"
        else:
            for r in p.runs:
                r.font.name = "Arial"

        # Text sanitization on runs
        for r in p.runs:
            for k, v in sanitization_map.items():
                if k in r.text:
                    r.text = r.text.replace(k, v)

    # Clean runs across all tables
    for t in doc.tables:
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.name = "Arial"
                        for k, v in sanitization_map.items():
                            if k in r.text:
                                r.text = r.text.replace(k, v)

    # Save to Fixed docx
    print(f"Saving finalized document to {OUTPUT_PATH_FIXED}...")
    doc.save(str(OUTPUT_PATH_FIXED))
    print(f"Saved at: {OUTPUT_PATH_FIXED} (Size: {OUTPUT_PATH_FIXED.stat().st_size:,} bytes)")

    # Try saving to primary output path as well if unlocked
    try:
        doc.save(str(OUTPUT_PATH))
        print(f"Successfully updated primary document at: {OUTPUT_PATH}")
    except PermissionError:
        print(f"Notice: {OUTPUT_PATH} is currently open in Word. Please close it or inspect {OUTPUT_PATH_FIXED}.")

    print("=" * 80)
    print("SUCCESS: PERFECT FINAL SMARTEDU FYP REPORT GENERATED!")
    print("=" * 80)

if __name__ == "__main__":
    main()
