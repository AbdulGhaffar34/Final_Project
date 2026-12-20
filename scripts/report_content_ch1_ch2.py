"""COMSATS FYP Report Generator - Chapters 1 & 2 Paragraph Definitions."""

CH1_CH2_PARAS = {
    # Divider 1
    205: ("Chapter 1", "Divider Title", True, None, 22.0, "center"),
    206: ("Introduction", "Divider Title", True, None, 22.0, "center"),
    207: ("", None, False, None, 12.0, "left"),
    
    # 1 Introduction
    208: ("1 Introduction", "Heading 1", True, None, 16.0, "left"),
    209: ("This chapter provides an exhaustive orientation to the SmartEdu enterprise academic platform. It outlines the overarching project vision, explores direct academic relevance to undergraduate computer science coursework, and provides a comprehensive literature review of contemporary campus ERPs, learning management systems (LMS), and AI tutoring systems.", "Normal", False, None, 12.0, "justify"),
    210: ("Higher education institutions operate complex, interconnected ecosystems consisting of students, faculty, administrative registrars, transit fleets, and facility infrastructures. In traditional university environments, these domains are serviced by isolated legacy applications or manual spreadsheets, leading to information silos, scheduling collisions, and severe administrative overhead.", "Normal", False, None, 12.0, "justify"),
    211: ("SmartEdu replaces this fragmented landscape with an integrated, multi-tenant distributed architecture featuring a Universal Adaptive Campus Gateway and an Autonomous AI Self-Learning Studio powered by Retrieval-Augmented Generation (RAG) and LangGraph agentic workflows.", "Normal", False, None, 12.0, "justify"),
    
    # 1.1 Brief
    212: ("1.1 Brief", "Heading 2", True, None, 14.0, "left"),
    213: ("SmartEdu is an enterprise-scale distributed academic operating system designed specifically to resolve systemic inefficiencies across modern university campuses. The platform eliminates traditional login friction by presenting an instant-access Universal Gateway housing eight core operational modules: Student Portal, Intelligent Timetable, Dynamic Space Finder, Campus Hub Directory, Commuter Transport Telemetry, Sports Week Gala Portal, Faculty Command Console, and AI Self-Learning Studio.", "Normal", False, None, 12.0, "justify"),
    214: ("Beyond routine administrative workflows, SmartEdu introduces an autonomous, curriculum-grounded AI learning engine. Leveraging Google Gemini 2.0 Flash [5], text-embedding-004, and PostgreSQL pgvector [7], [8], students ingest course documents (.pdf, .docx, .pptx) into a deduplicated Subject Vault and generate interactive assessments calibrated to Bloom's Revised Taxonomy [3], [4], complete with step-by-step LaTeX mathematical proofs [19] rendered in KaTeX [16].", "Normal", False, None, 12.0, "justify"),
    215: ("The platform is engineered using modern software engineering paradigms [10], [11]: an asynchronous FastAPI backend microservices architecture [12], [30], a responsive React 19 single-page application with Tailwind CSS [13], and robust PostgreSQL 16 relational storage [7] enforcing role-based access control (RBAC) and cryptographic audit trails [20], [21].", "Normal", False, None, 12.0, "justify"),
    216: ("The outcome of this work is a production-ready, highly extensible platform that bridges campus daily logistics with autonomous cognitive learning, validated across comprehensive automated and manual test suites [33], [34].", "Normal", False, None, 12.0, "justify"),
    
    # 1.2 Relevance to Course Modules
    217: ("1.2 Relevance to Course Modules", "Heading 2", True, None, 14.0, "left"),
    218: ("Database Systems: Relational schema normalization (3NF/BCNF), ACID transactions, composite foreign keys, pgvector extension for high-dimensional similarity indexes, and query optimization for high-concurrency timetable and space lookup queries.", "Normal", False, None, 12.0, "justify"),
    219: ("Software Engineering: Agile Scrum methodology, formal Software Requirements Specifications (SRS), Software Design Descriptions (SDD), requirement traceability matrices, and automated continuous integration/continuous deployment (CI/CD) pipelines.", "Normal", False, None, 12.0, "justify"),
    220: ("Artificial Intelligence: Retrieval-Augmented Generation (RAG), dense vector embeddings, cosine distance semantic retrieval, prompt engineering, cyclical LangGraph state machines, and Bloom's Taxonomy cognitive test synthesis.", "Normal", False, None, 12.0, "justify"),
    221: ("Distributed Systems & Cloud Architecture: Microservices decomposition, asynchronous ASGI request handling, RESTful API design, server-sent events for live telemetric updates, and containerized deployment with Docker.", "Normal", False, None, 12.0, "justify"),
    222: ("Web Technologies: Single-page application (SPA) architecture with React 19, TypeScript type safety, Tailwind CSS utility-first responsive styling, and TanStack Query client-side asynchronous caching.", "Normal", False, None, 12.0, "justify"),
    223: ("Information Security & Cryptography: Asymmetric RS256 JSON Web Tokens (JWT), memory-hard Argon2id password hashing, role-based access control (RBAC), and SHA-256 tamper-evident audit logging.", "Normal", False, None, 12.0, "justify"),
    224: ("Data Structures & Algorithms: Graph search algorithms for conflict-free timetable matrix scheduling, sliding-window rate limiters, priority queues for transit ETA telemetry, and SHA-256 hash-based file deduplication.", "Normal", False, None, 12.0, "justify"),
    225: ("Human-Computer Interaction (HCI): User-centered design, WCAG 2.1 Level AA accessibility compliance, responsive cross-viewport layouts, and cognitive load minimization via unified service discovery gateways.", "Normal", False, None, 12.0, "justify"),
    226: ("Object-Oriented Programming & Design Patterns: Repository pattern, Dependency Injection, Service Layer architecture, Factory Method for document extractors, and Pydantic data contract validation.", "Normal", False, None, 12.0, "justify"),
    227: ("Computer Communication & Networks: HTTP/2 transport protocols, TLS 1.3 cryptographic handshakes, CORS middleware policies, and low-latency API proxying.", "Normal", False, None, 12.0, "justify"),
    228: ("Operating Systems & System Telemetry: Multi-process concurrency, asynchronous event loops, background worker scheduling, and file I/O streaming pipelines.", "Normal", False, None, 12.0, "justify"),
    229: ("Discrete Mathematics: Graph theory for campus wayfinding and room scheduling, relational algebra for database query optimization, and propositional logic for automated assessment verification.", "Normal", False, None, 12.0, "justify"),
    
    # 1.3 Project Background
    230: ("1.3 Project Background", "Heading 2", True, None, 14.0, "left"),
    231: ("University institutions are dynamic micro-cities requiring high operational synchronization across classrooms, faculty office hours and student advising, transit shuttles, sports gala tournaments, and academic examinations. However, traditional higher education institutions remain burdened by legacy software architectures dating back decades.", "Normal", False, None, 12.0, "justify"),
    232: ("Existing campus enterprise resource planning (ERP) packages typically present rigid, multi-step authentication barriers before users can access basic information such as daily lecture schedules or bus timings. Students seeking quiet study spaces are forced to walk across multiple academic blocks because room schedules are posted on physical noticeboards.", "Normal", False, None, 12.0, "justify"),
    233: ("Furthermore, annual campus events such as Sports Week suffer from software obsolescence. Traditional portals hardcode Sports Week as a static dashboard card that remains empty and non-functional for 11 months of the year, providing zero value during hackathons or career fairs.", "Normal", False, None, 12.0, "justify"),
    234: ("Crucially, students lack self-directed learning tools that bridge lecture slides and examination preparation. Generic commercial AI chatbots hallucinate outside syllabus bounds, while manual assessment authoring imposes an unsustainable burden on university instructors. SmartEdu was conceived to solve these interconnected operational and pedagogical challenges within a single unified platform.", "Normal", False, None, 12.0, "justify"),
    
    # 1.4 Literature Review
    235: ("1.4 Literature Review", "Heading 2", True, None, 14.0, "left"),
    236: ("A thorough review of existing literature and deployed commercial systems reveals major architectural divides across academic management and educational AI platforms.", "Normal", False, None, 12.0, "justify"),
    237: ("Institutional Learning Management Systems: Platforms such as Moodle, Canvas, and Blackboard provide robust gradebook management and document repositories. However, their user experiences are historically cumbersome, mobile interfaces are severely restricted, and they lack dynamic real-time physical campus operational tracking (such as transit ETAs or vacant classroom discovery).", "Normal", False, None, 12.0, "justify"),
    238: ("Campus Enterprise ERP Systems: Commercial ERP solutions (such as PeopleSoft Campus Solutions, Ellucian Banner, and SAP Student Lifecycle Management) offer deep relational record-keeping. However, these systems are monolithic, closed-source, notoriously slow to adapt, and require complex authentication even for public schedule inquiries.", "Normal", False, None, 12.0, "justify"),
    239: ("AI Tutoring & Assessment Frameworks: Contemporary platforms like Khanmigo and Duolingo Max demonstrate the power of LLMs in education. However, they rely on pre-packaged static curricula and cannot dynamically ingest institution-specific syllabus outlines, custom faculty lecture slides, or university past papers.", "Normal", False, None, 12.0, "justify"),
    240: ("Retrieval-Augmented Generation (RAG) Architectures: Modern research in dense vector retrieval demonstrates that grounding LLM generation on domain-specific vector embeddings dramatically reduces factual hallucinations [1], [2]. By combining dense vector indexes with semantic chunking [8], systems can retrieve exact textual passages to support generated answers [5].", "Normal", False, None, 12.0, "justify"),
    241: ("Bloom's Revised Taxonomy in Automated Assessment: Educational measurement research emphasizes testing across multiple cognitive dimensions—from Remember and Understand to Apply, Analyze, and Evaluate [3], [4]. Most existing automated test generators generate superficial recall multiple-choice questions, failing to synthesize complex analytical problems or numerical proofs.", "Normal", False, None, 12.0, "justify"),
    242: ("Campus Wayfinding & Fleet Telemetry: Transit tracking in university environments is frequently managed through separate third-party GPS apps, while indoor spatial room navigation and automated timetable scheduling [23], [24] are entirely unaddressed, leaving students disconnected from physical campus spaces [25], [26].", "Normal", False, None, 12.0, "justify"),
    243: ("Event Management Engines: University sports tournaments and hackathons require dynamic bracket progression, live point tables, and real-time ground assignments, which static university portals fail to support [36].", "Normal", False, None, 12.0, "justify"),
    244: ("Table 1.1 compares SmartEdu with representative existing educational and enterprise systems.", "Normal", False, None, 12.0, "justify"),
    245: ("Table 1.1: Comparative Analysis of Institutional LMS vs. SmartEdu Platform", "Table Caption", True, None, 9.0, "left"),
    
    # 1.5 Analysis from Literature Review
    246: ("1.5 Analysis from Literature Review (in the context of your project)", "Heading 2", True, None, 14.0, "left"),
    247: ("The comparative analysis identifies five fundamental gaps in existing academic solutions: (1) The Architectural Disconnect between operational campus telemetry and course delivery; (2) The Heavy Assessment Authoring Burden resting entirely on human instructors; (3) The Ungrounded LLM Risk where commercial chatbots hallucinate outside syllabus bounds; (4) The Absence of Cognitive Topic Mastery Profiling across syllabus units; and (5) The Enterprise Rigidity of legacy ERP portals requiring mandatory logins for public inquiries.", "Normal", False, None, 12.0, "justify"),
    248: ("SmartEdu addresses Gap 1 by unifying eight distinct operational modules into a single distributed platform, sharing a common PostgreSQL relational core and React client framework.", "Normal", False, None, 12.0, "justify"),
    249: ("To resolve Gaps 2 and 3, SmartEdu's AI Self-Learning Studio incorporates a Subject Ingestion Vault and a multi-node LangGraph orchestration pipeline that grounds Google Gemini 2.0 Flash on vector-indexed lecture slides, guaranteeing that generated questions cite exact course materials.", "Normal", False, None, 12.0, "justify"),
    250: ("Gap 4 is resolved through an autonomous Topic Mastery Profiler that analyzes student diagnostic performance, plots cognitive proficiencies on multi-axis SVG radar charts, and offers a 1-click Smart Regenerate action focusing strictly on identified knowledge deficiencies.", "Normal", False, None, 12.0, "justify"),
    251: ("Finally, Gap 5 is eliminated by the Universal Adaptive Campus Gateway, which exposes open information cards (timetables, transit schedules, vacant room finder, campus directory) without requiring credentials, while strictly gating student and faculty records behind multi-tenant RBAC boundaries.", "Normal", False, None, 12.0, "justify"),
    252: ("This synthesis confirms that SmartEdu represents an innovative, comprehensive advancement over existing fragmented systems.", "Normal", False, None, 12.0, "justify"),
    
    # 1.6 Methodology
    253: ("1.6 Methodology and Software Lifecycle for This Project", "Heading 2", True, None, 14.0, "left"),
    254: ("SmartEdu was developed using an iterative Agile Scrum methodology structured into six specialized two-week sprints [22]. This approach facilitated continuous alignment with institutional requirements [15], [34], rapid prototype validation, and iterative refinement of both operational services and AI pipelines [33], [35].", "Normal", False, None, 12.0, "justify"),
    255: ("Sprint 1 (Architecture & Security Core): Formulated domain entity models, configured PostgreSQL 16 schema [7], and implemented FastAPI asynchronous microservices [12] with RS256 JWT authentication [20] and Argon2id password hashing [21].", "Normal", False, None, 12.0, "justify"),
    256: ("Sprint 2 (Universal Gateway & Student Cockpit): Developed the React 19 single-page application [13], 8-module discovery dashboard, student course cockpit with HEC attendance dials [15], and 8-card subject command centers adhering to WCAG 2.1 Level AA accessibility standards [14].", "Normal", False, None, 12.0, "justify"),
    257: ("Sprint 3 (Timetable Engine & Dynamic Space Finder): Implemented weekly class schedule matrices for students and faculty based on automated scheduling principles [23], [24], alongside block-wise vacant room searching with student capacity metrics.", "Normal", False, None, 12.0, "justify"),
    258: ("Sprint 4 (Campus Transit & Spatial Directory): Built commuter route schedules with stop-level ETA calculations [25], [26], vehicle assignments, and the Campus Hub office and faculty directory.", "Normal", False, None, 12.0, "justify"),
    259: ("Sprint 5 (Marquee Events & Sports Gala): Engineered the dynamic seasonal event state engine (Sports Week, Tech Gala, Career Fair), fixture scheduling, elimination brackets, and department trophy leaderboards.", "Normal", False, None, 12.0, "justify"),
    260: ("Sprint 6 (AI Self-Learning Studio & Evaluation): Implemented the Subject Ingestion Vault (.pdf, .docx, .pptx), Google Gemini RAG pipeline [2], [5], LangGraph Bloom's test generator [6], KaTeX LaTeX math proof solver [16], [19], and SVG Topic Mastery Radar [17], [18].", "Normal", False, None, 12.0, "justify"),
    261: ("Continuous testing accompanied every sprint, combining unit tests, functional verification, and automated end-to-end integration workflows.", "Normal", False, None, 12.0, "justify"),
    262: ("Git version control with feature branches and pull request code reviews ensured continuous code quality, clean architecture adherence, and zero merge conflicts.", "Normal", False, None, 12.0, "justify"),
    263: ("Stakeholder feedback sessions were conducted at the conclusion of each sprint with undergraduate students and faculty supervisors to validate usability.", "Normal", False, None, 12.0, "justify"),
    264: ("This agile lifecycle ensured high software reliability, robust architectural cohesion, and on-time project completion.", "Normal", False, None, 12.0, "justify"),
    
    # 1.6.1 Rationale
    265: ("1.6.1 Rationale behind Selected Methodology", "Heading 3", True, None, 14.0, "left"),
    266: ("The Agile Scrum methodology was chosen because an enterprise academic operating system requires balancing complex deterministic operational logic (timetables, space allocations, RBAC) with probabilistic generative AI components (Gemini RAG, Bloom's test drafting).", "Normal", False, None, 12.0, "justify"),
    267: ("Iterative development allowed early stabilization of core relational schemas and authentication services before introducing complex multi-node LangGraph workflows and pgvector embeddings.", "Normal", False, None, 12.0, "justify"),
    268: ("Furthermore, frequent testing allowed prompt tuning and RAG temperature calibration to occur concurrently with user interface refinement, avoiding costly architectural refactoring.", "Normal", False, None, 12.0, "justify"),
    269: ("", None, False, None, 12.0, "left"), # sectPr
    
    # Divider 2
    270: ("Chapter 2", "Divider Title", True, None, 22.0, "center"),
    271: ("Problem Definition", "Divider Title", True, None, 22.0, "center"),
    272: ("", None, False, None, 12.0, "left"),
    
    # 2 Problem Definition
    273: ("2 Problem Definition", "Heading 1", True, None, 16.0, "left"),
    274: ("This chapter formally defines the operational bottlenecks, user friction points, and pedagogical gaps addressed by SmartEdu. It enumerates the complete project deliverables, establishes technical development specifications, and analyzes existing legacy campus solutions.", "Normal", False, None, 12.0, "justify"),
    
    # 2.1 Problem Statement
    275: ("2.1 Problem Statement", "Heading 2", True, None, 14.0, "left"),
    276: ("Contemporary university campuses suffer from systemic operational fragmentation. Critical academic and logistical services—student course progress, daily timetable matrices, classroom availability, commuter shuttle schedules, faculty office directories, and sports gala management—exist as disjointed applications or static physical notices.", "Normal", False, None, 12.0, "justify"),
    277: ("This fragmentation imposes significant daily friction on students and faculty. Students cannot quickly determine whether a classroom is unoccupied for study sessions without physically traversing campus blocks. Commuter students lack stop-by-stop transit arrival ETAs, leading to missed shuttles or prolonged wait times.", "Normal", False, None, 12.0, "justify"),
    278: ("Mandatory login barriers on traditional portals impede public discovery of general campus information, frustrating visitors, prospective students, and daily commuters.", "Normal", False, None, 12.0, "justify"),
    279: ("At an institutional level, annual events like Sports Week are hardcoded into static portal modules, leaving non-functional, obsolete UI cards on dashboards for eleven months of the year rather than dynamically morphing to reflect tech galas or career fairs.", "Normal", False, None, 12.0, "justify"),
    280: ("Pedagogically, students lack grounded self-learning tools. Commercial generative AI tools hallucinate outside course curricula, while manual quiz creation imposes overwhelming time demands on instructors. Students have no automated means to ingest their specific lecture slides, generate practice assessments aligned with Bloom's Taxonomy, or visualize cognitive topic mastery gaps.", "Normal", False, None, 12.0, "justify"),
    281: ("SmartEdu directly solves these challenges through an integrated, multi-tenant digital ecosystem uniting daily campus operations with autonomous cognitive learning.", "Normal", False, None, 12.0, "justify"),
    
    # 2.2 Deliverables
    282: ("2.2 Deliverables and Development Requirements", "Heading 2", True, None, 14.0, "left"),
    283: ("The project encompasses production-grade software deliverables spanning backend microservices, responsive web clients, relational database schemas, and AI pipeline orchestration.", "Normal", False, None, 12.0, "justify"),
    
    # 2.2.1 Deliverables
    284: ("2.2.1 Deliverables", "Heading 3", True, None, 14.0, "left"),
    285: ("1. Universal Adaptive Campus Gateway: A zero-friction discovery dashboard presenting 8 operational cards with instant search and keyboard shortcuts.", "Normal", False, None, 12.0, "justify"),
    286: ("2. Student Academic Cockpit: Course command center displaying credit hours, instructors, HEC attendance progress dials, and 8-card subject detail views.", "Normal", False, None, 12.0, "justify"),
    287: ("3. Intelligent Weekly Timetable Engine: Dual student and faculty schedule matrices with classroom numbers, student capacities, and current-time markers.", "Normal", False, None, 12.0, "justify"),
    288: ("4. Dynamic Space Finder & Free Slot Navigator: Multi-block room availability explorer with student capacity metrics and 90-minute reservation holds.", "Normal", False, None, 12.0, "justify"),
    289: ("5. Smart Transit Commuter Telemetry: Planned commuter routes and campus shuttle schedules with stop-level arrival ETAs and vehicle details.", "Normal", False, None, 12.0, "justify"),
    290: ("6. Campus Hub Spatial Directory: Comprehensive directory of faculty offices (block and floor), classrooms, and campus facilities with search.", "Normal", False, None, 12.0, "justify"),
    291: ("7. Marquee Events & Sports Gala Portal: Calendar state engine morphing between Sports Week, Tech Gala, and Career Fair with live fixture schedules and trophy standings.", "Normal", False, None, 12.0, "justify"),
    292: ("8. Dedicated Faculty Command Portal: Authenticated workspace for instructors to manage courses, verify attendance, and view teaching timetables.", "Normal", False, None, 12.0, "justify"),
    293: ("9. AI Self-Learning & Adaptive Assessment Studio: Subject Ingestion Vault (.pdf, .docx, .pptx), LangGraph Bloom's test generator, KaTeX math proof solver, and SVG Topic Mastery Radar.", "Normal", False, None, 12.0, "justify"),
    294: ("10. Comprehensive Documentation: Complete SRS, SDD, API catalog, test verification reports, and user manuals.", "Normal", False, None, 12.0, "justify"),
    
    # 2.2.2 Requirements
    295: ("2.2.2 Development Requirements", "Heading 3", True, None, 14.0, "left"),
    296: ("Development requirements encompass architectural modularity, enterprise security, high throughput, and strict cross-platform compatibility.", "Normal", False, None, 12.0, "justify"),
    
    # 2.2.2.1 Technical Development Requirements
    297: ("2.2.2.1 Technical Development Requirements", "Heading 4", True, None, 14.0, "left"),
    298: ("Backend Framework: Python 3.11+ with asynchronous FastAPI framework, ASGI concurrency, and Pydantic v2 data schema validation.", "Normal", False, None, 12.0, "justify"),
    299: ("Relational & Vector Persistence: PostgreSQL 16 relational database with pgvector extension for dense 768-dimensional similarity indexing.", "Normal", False, None, 12.0, "justify"),
    300: ("Frontend Client: Single-page application built with React 19, TypeScript 5.9, Tailwind CSS 4, and Vite bundler.", "Normal", False, None, 12.0, "justify"),
    301: ("AI & Orchestration Engine: Google Gemini 2.0 Flash API, text-embedding-004, and LangGraph multi-node state graph execution engine.", "Normal", False, None, 12.0, "justify"),
    302: ("Mathematical Proof Rendering: KaTeX 0.16 client-side LaTeX typesetting library for complex mathematical expressions and proofs.", "Normal", False, None, 12.0, "justify"),
    303: ("Document Processing: PyMuPDF (fitz), python-docx, and python-pptx binary extractors with SHA-256 hash deduplication.", "Normal", False, None, 12.0, "justify"),
    304: ("Authentication & Security: Cryptographic RS256 JWT tokens, memory-hard Argon2id password hashing, and role-based access control.", "Normal", False, None, 12.0, "justify"),
    305: ("State Management: TanStack Query v5 for asynchronous server state synchronization and cache invalidation.", "Normal", False, None, 12.0, "justify"),
    306: ("Data Visualization: Recharts declarative SVG charting library for interactive multi-axis Topic Mastery Radar charts.", "Normal", False, None, 12.0, "justify"),
    307: ("Containerization & CI/CD: Multi-stage Docker containers with automated GitHub Actions testing pipelines.", "Normal", False, None, 12.0, "justify"),
    308: ("Compliance: Strict adherence to WCAG 2.1 Level AA accessibility and HEC academic governance guidelines.", "Normal", False, None, 12.0, "justify"),
    
    309: ("Table 2.1: Tools and Technologies Used in SmartEdu", "Table Caption", True, None, 9.0, "left"),
    310: ("Table 2.1 summarizes the complete technology stack powering SmartEdu, chosen to guarantee high concurrency, enterprise security, and sub-second UI responsiveness.", "Normal", False, None, 12.0, "justify"),
    
    # 2.3 Current System
    311: ("2.3 Current System (if applicable to your project)", "Heading 2", True, None, 14.0, "left"),
    312: ("The current campus operational infrastructure relies on a patchwork of disconnected legacy solutions. Class registration and student grades are managed via a traditional web portal that requires multiple login steps and fails to adapt to mobile viewports.", "Normal", False, None, 12.0, "justify"),
    313: ("Lecture timetable matrices are distributed as static PDF files or printed posters pinned to corridor noticeboards. Whenever a lecture schedule changes or a room is reassigned, updates fail to propagate to students in real time.", "Normal", False, None, 12.0, "justify"),
    314: ("There is no digital system for discovering unoccupied classrooms. Students searching for study spaces must physically inspect classrooms across academic blocks, causing hallway congestion and wasted study time.", "Normal", False, None, 12.0, "justify"),
    315: ("Commuter transit operations depend on fixed paper schedules or informal student messaging groups. Buses experience frequent route delays due to traffic, yet students have no visibility into vehicle locations or stop arrival ETAs.", "Normal", False, None, 12.0, "justify"),
    316: ("Campus event coordination is similarly fragmented. Sports Week fixtures are tracked on manual whiteboards or ad-hoc social media posts, resulting in scoring discrepancies and delayed bracket updates.", "Normal", False, None, 12.0, "justify"),
    317: ("Finally, academic study resources are limited to static slide uploads. Students have no automated, syllabus-grounded diagnostic assessment system to identify knowledge gaps before examinations. SmartEdu completely transforms this environment into a unified, intelligent academic operating system.", "Normal", False, None, 12.0, "justify"),
}

print("Part 3 Ch1 & Ch2 loaded.")
