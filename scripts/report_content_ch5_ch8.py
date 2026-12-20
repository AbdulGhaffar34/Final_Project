"""COMSATS FYP Report Generator - Chapters 5 to 8 Paragraph Definitions."""

CH5_CH8_PARAS = {
    # Divider 5
    489: ("Chapter 5", "Divider Title", True, None, 22.0, "center"),
    490: ("Implementation", "Divider Title", True, None, 22.0, "center"),
    491: ("", None, False, None, 12.0, "left"),
    
    # 5 Implementation
    492: ("5 Implementation", "Heading 1", True, None, 16.0, "left"),
    493: ("This chapter details the technical implementation of SmartEdu, including core deterministic and generative AI algorithms, external application programming interfaces (APIs), and the design of the user interface.", "Normal", False, None, 12.0, "justify"),
    
    # 5.1 Algorithm
    494: ("5.1 Algorithm", "Heading 2", True, None, 14.0, "left"),
    495: ("The platform's operational precision, academic governance, and cognitive AI workflows are governed by eight primary algorithms.", "Normal", False, None, 12.0, "justify"),
    
    # Algorithm 5.1.1
    496: ("5.1.1 Multi-Tenant Role-Enforced Login Algorithm", "Heading 3", True, None, 14.0, "left"),
    497: ("Function: AuthenticateAndEnforceRole(email, password, targetPortalRole, clientIP)", "Normal", False, True, 11.5, "left"),
    498: ("Input: email (string), password (string), targetPortalRole (string), clientIP (string)", "Normal", False, None, 11.0, "left"),
    499: ("Output: RS256 JWT access token and session cookie, or HTTP 401/403 rejection", "Normal", False, None, 11.0, "left"),
    500: ("Pseudocode:", "Normal", True, None, 11.0, "left"),
    501: ("1.\tApply sliding-window rate limit on (clientIP, email); reject if > 5 attempts in 60s.", "Numbered Item", False, None, 11.0, "justify"),
    502: ("2.\tQuery User record by email; if absent, execute dummy constant-time hash comparison.", "Numbered Item", False, None, 11.0, "justify"),
    503: ("3.\tVerify password against stored Argon2id hash; on mismatch, log security audit failure.", "Numbered Item", False, None, 11.0, "justify"),
    504: ("4.\tCheck User.roles: if targetPortalRole specified and missing, reject with HTTP 403 Forbidden.", "Numbered Item", False, None, 11.0, "justify"),
    505: ("5.\tMint RS256 JWT access token with claims sub, roles, permissions, iss, aud, exp (15 min).", "Numbered Item", False, None, 11.0, "justify"),
    506: ("6.\tGenerate rotating refresh token and store SHA-256 hash in database (7-day expiry).", "Numbered Item", False, None, 11.0, "justify"),
    507: ("7.\tSet HttpOnly, Secure, SameSite=Lax cookies and record login audit event in database.", "Numbered Item", False, None, 11.0, "justify"),
    508: ("8.\tReturn HTTP 200 with access token and user metadata profile payload.", "Numbered Item", False, None, 11.0, "justify"),
    509: ("9.\tIf client requests biometric passkey, verify WebAuthn credential and issue session.", "Numbered Item", False, None, 11.0, "justify"),
    510: ("10.\tEnforce strict multi-tenant isolation, preventing unauthorized cross-portal access.", "Numbered Item", False, None, 11.0, "justify"),
    
    # Algorithm 5.1.2
    511: ("5.1.2 Multi-Format Syllabus & Note Ingestion Vault Algorithm", "Heading 3", True, None, 14.0, "left"),
    512: ("Function: IngestAndIndexDocument(studentId, subjectId, fileBytes, fileName)", "Normal", False, True, 11.5, "left"),
    513: ("Input: studentId (UUID), subjectId (UUID), fileBytes (binary), fileName (string)", "Normal", False, None, 11.0, "left"),
    514: ("Output: Document ingestion summary with extracted topic units and chunk count", "Normal", False, None, 11.0, "left"),
    515: ("Pseudocode:", "Normal", True, None, 11.0, "left"),
    516: ("1.\tValidate extension and MIME magic bytes (.pdf, .docx, .pptx); reject others with HTTP 415.", "Numbered Item", False, None, 11.0, "justify"),
    517: ("2.\tCalculate aggregate storage for studentId; reject if > 100MB quota with HTTP 413.", "Numbered Item", False, None, 11.0, "justify"),
    518: ("3.\tCompute fileHash = SHA-256(fileBytes); check if duplicate exists for studentId.", "Numbered Item", False, None, 11.0, "justify"),
    519: ("4.\tIf duplicate found, link existing chunks immediately without re-embedding.", "Numbered Item", False, None, 11.0, "justify"),
    520: ("5.\tExtract text: pypdf for PDF, python-docx for DOCX, python-pptx for PPTX.", "Numbered Item", False, None, 11.0, "justify"),
    521: ("6.\tSplit extracted text into semantic chunks of 500 tokens with 50-token sliding overlaps.", "Numbered Item", False, None, 11.0, "justify"),
    522: ("7.\tGenerate 768-dimensional vector embeddings via Google text-embedding-004.", "Numbered Item", False, None, 11.0, "justify"),
    523: ("8.\tInsert into PostgreSQL learning_document_chunks table using pgvector HNSW index.", "Numbered Item", False, None, 11.0, "justify"),
    524: ("9.\tExtract syllabus topic units via Gemini and update SubjectVault topic registry.", "Numbered Item", False, None, 11.0, "justify"),
    525: ("10.\tRelease storage locks and return HTTP 201 with document summary and indexed chunk metadata.", "Numbered Item", False, None, 11.0, "justify"),
    
    # Algorithm 5.1.3
    526: ("5.1.3 LangGraph Bloom's Taxonomy Test Generation Algorithm", "Heading 3", True, None, 14.0, "left"),
    527: ("Function: GenerateBloomsTaxonomyAssessment(subjectId, questionCount, bloomTier, topicFilters)", "Normal", False, True, 11.5, "left"),
    528: ("Input: subjectId (UUID), questionCount (int), bloomTier (string), topicFilters (list)", "Normal", False, None, 11.0, "left"),
    529: ("Output: Validated assessment JSON conforming to Pydantic schema with KaTeX proofs", "Normal", False, None, 11.0, "left"),
    530: ("Pseudocode:", "Normal", True, None, 11.0, "left"),
    531: ("1.\tInitialize LangGraph StateGraph (topics, questions, proofs, errors, retryCount=0).", "Numbered Item", False, None, 11.0, "justify"),
    532: ("2.\tNode RetrievalNode: Execute vector similarity search in pgvector for topic chunks.", "Numbered Item", False, None, 11.0, "justify"),
    533: ("3.\tNode DraftQuestionNode: Prompt Google Gemini 2.0 Flash with Bloom tier cognitive rubrics.", "Numbered Item", False, None, 11.0, "justify"),
    534: ("4.\tNode DistractorAuditorNode: Verify distractor plausibility and assert option uniqueness.", "Numbered Item", False, None, 11.0, "justify"),
    535: ("5.\tNode NumericalSolverNode: For quantitative items, author step-by-step LaTeX proofs.", "Numbered Item", False, None, 11.0, "justify"),
    536: ("6.\tQuality Gate: If schema validation fails and retryCount < 2, re-route to DraftQuestionNode.", "Numbered Item", False, None, 11.0, "justify"),
    537: ("7.\tIf retryCount reaches 2, route to FallbackTemplateNode to guarantee deterministic delivery.", "Numbered Item", False, None, 11.0, "justify"),
    538: ("8.\tPersist Assessment and Questions records in PostgreSQL database with unique attempt ID.", "Numbered Item", False, None, 11.0, "justify"),
    539: ("9.\tReturn structured assessment payload with questions, options, and timer duration.", "Numbered Item", False, None, 11.0, "justify"),
    
    # Algorithm 5.1.4
    540: ("5.1.4 Step-by-Step LaTeX Numerical Proof & Auto-Audit Algorithm", "Heading 3", True, None, 14.0, "left"),
    541: ("Function: AuthorAndValidateLatexProof(questionText, optionsList, correctKey)", "Normal", False, True, 11.5, "left"),
    542: ("Input: questionText (string), optionsList (list), correctKey (string)", "Normal", False, None, 11.0, "left"),
    543: ("Output: Sanitized step-by-step LaTeX solution proof with verified KaTeX syntax", "Normal", False, None, 11.0, "left"),
    544: ("Pseudocode:", "Normal", True, None, 11.0, "left"),
    545: ("1.\tAnalyze questionText for quantitative tokens (equations, units, numerical values).", "Numbered Item", False, None, 11.0, "justify"),
    546: ("2.\tIf non-quantitative, author standard pedagogical conceptual explanation.", "Numbered Item", False, None, 11.0, "justify"),
    547: ("3.\tPrompt Gemini with structured math prompt requesting given variables, governing formulas, substitutions, and answer.", "Numbered Item", False, None, 11.0, "justify"),
    548: ("4.\tSanitize math delimiters: convert bare [ ... ] to $$ ... $$ and bare ( ... ) to $ ... $.", "Numbered Item", False, None, 11.0, "justify"),
    549: ("5.\tScan proof text for unsupported LaTeX macros; replace with standard KaTeX-compatible AMS macros.", "Numbered Item", False, None, 11.0, "justify"),
    550: ("6.\tParse mathematical syntax tree with KaTeX grammar validator to confirm zero syntax errors.", "Numbered Item", False, None, 11.0, "justify"),
    551: ("7.\tIf syntax errors are detected, invoke automatic math repair prompt to reconstruct valid equations.", "Numbered Item", False, None, 11.0, "justify"),
    552: ("8.\tEnsure final computed value strictly matches the value in optionsList[correctKey].", "Numbered Item", False, None, 11.0, "justify"),
    553: ("9.\tWrap final numerical answer in bold LaTeX \\mathbf{...} box for clear visual hierarchy.", "Numbered Item", False, None, 11.0, "justify"),
    554: ("10.\tReturn verified LaTeX proof string for client-side rendering without DOM corruption.", "Numbered Item", False, None, 11.0, "justify"),
    
    # Algorithm 5.1.5
    555: ("5.1.5 Topic Mastery Profiling & Cognitive Radar Algorithm", "Heading 3", True, None, 14.0, "left"),
    556: ("Function: ComputeTopicMasteryRadar(studentId, subjectId)", "Normal", False, True, 11.5, "left"),
    557: ("Input: studentId (UUID), subjectId (UUID)", "Normal", False, None, 11.0, "left"),
    558: ("Output: Topic mastery records with cognitive categorizations and normalized radar polygon coordinates", "Normal", False, None, 11.0, "left"),
    559: ("Pseudocode:", "Normal", True, None, 11.0, "left"),
    560: ("1.\tQuery completed assessment attempts for (studentId, subjectId) over past 30 days.", "Numbered Item", False, None, 11.0, "justify"),
    561: ("2.\tGroup submitted question responses by syllabus topic unit tag.", "Numbered Item", False, None, 11.0, "justify"),
    562: ("3.\tFor each topic T, calculate raw accuracy = (correct_answers / total_questions) * 100.", "Numbered Item", False, None, 11.0, "justify"),
    563: ("4.\tApply temporal recency decay weight: w_i = exp(-0.05 * days_ago) to give priority to recent attempts.", "Numbered Item", False, None, 11.0, "justify"),
    564: ("5.\tCategorize mastery M_T: Strong (>= 75%), Moderate (50% <= M_T < 75%), or Weak (< 50%).", "Numbered Item", False, None, 11.0, "justify"),
    565: ("6.\tCompute normalized SVG radar polygon vertices (x_i, y_i) and cache payload in Redis (1-hour TTL).", "Numbered Item", False, None, 11.0, "justify"),
    
    # Algorithm 5.1.6
    566: ("5.1.6 Adaptive Weakness-Remediating Test Regeneration Algorithm", "Heading 3", True, None, 14.0, "left"),
    567: ("Function: SmartRegenerateWeaknessTest(studentId, subjectId)", "Normal", False, True, 11.5, "left"),
    568: ("Input: studentId (UUID), subjectId (UUID)", "Normal", False, None, 11.0, "left"),
    569: ("Output: New targeted practice test focusing strictly on student's weak syllabus areas", "Normal", False, None, 11.0, "left"),
    570: ("Pseudocode:", "Normal", True, None, 11.0, "left"),
    571: ("1.\tInvoke ComputeTopicMasteryRadar(studentId, subjectId) to obtain current topic proficiencies.", "Numbered Item", False, None, 11.0, "justify"),
    572: ("2.\tFilter syllabus topics where mastery category is 'Weak' (score < 50%).", "Numbered Item", False, None, 11.0, "justify"),
    573: ("3.\tIf no weak topics exist, select 'Moderate' topics (50–74%) for mastery reinforcement.", "Numbered Item", False, None, 11.0, "justify"),
    574: ("4.\tIf all topics >= 75%, select highest Bloom tiers ('Analyze' & 'Evaluate') across syllabus.", "Numbered Item", False, None, 11.0, "justify"),
    575: ("5.\tAssign question quotas inversely proportional to topic mastery score across selected topics.", "Numbered Item", False, None, 11.0, "justify"),
    576: ("6.\tExecute GenerateBloomsTaxonomyAssessment with weak topic filters and targeted question counts.", "Numbered Item", False, None, 11.0, "justify"),
    577: ("7.\tAttach diagnostic citations linking generated questions directly to relevant syllabus slides.", "Numbered Item", False, None, 11.0, "justify"),
    578: ("8.\tRecord diagnostic remediation intent in student analytics history for progress tracking.", "Numbered Item", False, None, 11.0, "justify"),
    579: ("9.\tConstruct tailored assessment payload with 'Targeted Gap Remediation' banner.", "Numbered Item", False, None, 11.0, "justify"),
    580: ("10.\tReturn new assessment instance ready for immediate student practice solver session.", "Numbered Item", False, None, 11.0, "justify"),
    
    # Algorithm 5.1.7
    581: ("5.1.7 Dynamic Room Scheduling & Free Slot Optimization Algorithm", "Heading 3", True, None, 14.0, "left"),
    582: ("Function: FindAvailableRoomsByBlock(targetDay, targetSlot, targetBlock)", "Normal", False, True, 11.5, "left"),
    583: ("Input: targetDay (DayOfWeek), targetSlot (SlotNumber), targetBlock (optional String)", "Normal", False, None, 11.0, "left"),
    584: ("Output: List of unoccupied rooms grouped block-wise with student seating capacities", "Normal", False, None, 11.0, "left"),
    585: ("Pseudocode:", "Normal", True, None, 11.0, "left"),
    586: ("1.\tQuery all active Room entities from database, filtered by targetBlock if specified.", "Numbered Item", False, None, 11.0, "justify"),
    587: ("2.\tQuery TimetableSlot records where day == targetDay and slot == targetSlot.", "Numbered Item", False, None, 11.0, "justify"),
    588: ("3.\tQuery active RoomHold reservations where day == targetDay, slot == targetSlot, and expires_at > now().", "Numbered Item", False, None, 11.0, "justify"),
    589: ("4.\tCompute occupiedRoomIds = set(TimetableSlot.room_id) UNION set(RoomHold.room_id).", "Numbered Item", False, None, 11.0, "justify"),
    590: ("5.\tCompute freeRooms = [room for room in allRooms if room.id not in occupiedRoomIds].", "Numbered Item", False, None, 11.0, "justify"),
    591: ("6.\tGroup freeRooms by campus building block (e.g., A Block, C Block, D Block) and sort by capacity descending.", "Numbered Item", False, None, 11.0, "justify"),
    592: ("7.\tReturn structured JSON payload with available room numbers, floor locations, and student capacities.", "Numbered Item", False, None, 11.0, "justify"),
    
    # Algorithm 5.1.8
    593: ("5.1.8 Real-Time Transit Arrival (ETA) Calculation Algorithm", "Heading 3", True, None, 14.0, "left"),
    594: ("Function: CalculateStopArrivalETAs(routeId, busNumber, currentTime)", "Normal", False, True, 11.5, "left"),
    595: ("Input: routeId (UUID), busNumber (String), currentTime (DateTime)", "Normal", False, None, 11.0, "left"),
    596: ("Output: Stop-by-stop schedule with estimated arrival times and delay status", "Normal", False, None, 11.0, "left"),
    597: ("Pseudocode:", "Normal", True, None, 11.0, "left"),
    598: ("1.\tFetch TransitRoute and ordered RouteStop points for routeId from database.", "Numbered Item", False, None, 11.0, "justify"),
    599: ("2.\tFetch active TransitVehicle record for busNumber (status, driver, scheduled_departure).", "Numbered Item", False, None, 11.0, "justify"),
    600: ("3.\tFetch any active RouteDisruption notices currently affecting routeId.", "Numbered Item", False, None, 11.0, "justify"),
    601: ("4.\tInitialize cumDelta = disruption.delay_minutes if active disruption exists else 0.", "Numbered Item", False, None, 11.0, "justify"),
    602: ("5.\tFor each stop S_i in RouteStop, calculate scheduledTime = scheduled_departure + S_i.offset_minutes.", "Numbered Item", False, None, 11.0, "justify"),
    603: ("6.\tCalculate estimatedTime = scheduledTime + cumDelta, and set status ('On Time' or 'Delayed').", "Numbered Item", False, None, 11.0, "justify"),
    604: ("7.\tCache route ETA matrix in Redis (30-second TTL) and return structured transit schedule payload.", "Numbered Item", False, None, 11.0, "justify"),
    
    # 5.2 External APIs
    605: ("5.2 External APIs", "Heading 2", True, None, 14.0, "left"),
    606: ("SmartEdu integrates specialized external APIs and libraries to support multimodal generative AI, mathematical rendering, vector persistence, and enterprise security.", "Normal", False, None, 12.0, "justify"),
    607: ("5.2.1 Google Gemini 2.0 Flash API", "Heading 3", True, None, 14.0, "left"),
    608: ("Employed as the core reasoning LLM for Bloom's Taxonomy assessment drafting, question distractor validation, and step-by-step mathematical proof synthesis with sub-second response times.", "Normal", False, None, 12.0, "justify"),
    609: ("5.2.2 Google text-embedding-004 API", "Heading 3", True, None, 14.0, "left"),
    610: ("Generates dense 768-dimensional vector embeddings for uploaded syllabus units, lecture slides, and past papers, powering semantic similarity search in the RAG vault.", "Normal", False, None, 12.0, "justify"),
    611: ("5.2.3 LangGraph StateGraph Framework API", "Heading 3", True, None, 14.0, "left"),
    612: ("Orchestrates cyclic multi-node agentic workflows for assessment generation, distractor validation, numerical verification, and error recovery loops.", "Normal", False, None, 12.0, "justify"),
    613: ("5.2.4 pgvector PostgreSQL Extension API", "Heading 3", True, None, 14.0, "left"),
    614: ("Provides approximate nearest neighbor (HNSW/IVFFlat) cosine similarity vector indexing inside PostgreSQL, allowing integrated relational and vector queries.", "Normal", False, None, 12.0, "justify"),
    615: ("5.2.5 PyMuPDF (fitz) & python-docx API", "Heading 3", True, None, 14.0, "left"),
    616: ("Parses multi-format course outlines, lecture slide decks, and DOCX past papers, extracting layout-aware text blocks with SHA-256 deduplication.", "Normal", False, None, 12.0, "justify"),
    617: ("5.2.6 KaTeX 0.16 Mathematical Typesetting API", "Heading 3", True, None, 14.0, "left"),
    618: ("Client-side math typesetting engine that renders complex mathematical formulas, matrices, and LaTeX derivations with zero layout shifts.", "Normal", False, None, 12.0, "justify"),
    619: ("5.2.7 FastAPI & Pydantic v2 Framework API", "Heading 3", True, None, 14.0, "left"),
    620: ("Asynchronous Python web microservice framework providing automated OpenAPI documentation, high-speed serialization, and strict data validation.", "Normal", False, None, 12.0, "justify"),
    621: ("5.2.8 PyJWT & Passlib (Argon2id) API", "Heading 3", True, None, 14.0, "left"),
    622: ("Cryptographic token provider implementing RS256 asymmetric signing for access tokens and Argon2id memory-hard password hashing.", "Normal", False, None, 12.0, "justify"),
    623: ("5.2.9 React 19 & TanStack Query 5 API", "Heading 3", True, None, 14.0, "left"),
    624: ("Declarative component library and asynchronous server-state manager powering responsive single-page interactions and optimistic UI updates.", "Normal", False, None, 12.0, "justify"),
    625: ("5.2.10 Recharts & Lucide React Iconography API", "Heading 3", True, None, 14.0, "left"),
    626: ("Provides SVG declarative charting for multi-axis Topic Mastery Radars and unified iconography across the Universal Campus Gateway.", "Normal", False, None, 12.0, "justify"),
    627: ("Table 5.1: Details of APIs Used in the Project", "Table Caption", True, None, 9.0, "left"),
    
    # 5.3 User Interface
    628: ("5.3 User Interface", "Heading 2", True, None, 14.0, "left"),
    629: ("The SmartEdu interface is engineered with React 19, Tailwind CSS, and Lucide React icons, adhering strictly to WCAG 2.1 Level AA accessibility standards across desktop and mobile viewports.", "Normal", False, None, 12.0, "justify"),
    
    # 12 Figure Descriptions and Captions
    630: ("The Universal Adaptive Campus Gateway provides instant discovery across all eight operational service cards without login barriers, featuring instant keyboard search.", "Normal", False, None, 12.0, "justify"),
    631: ("", None, False, None, 12.0, "left"), # drawing cleared
    632: ("Figure 5.1: Universal Adaptive Campus Gateway & Main Dashboard", "Figure Caption", True, None, 9.0, "center"),
    
    633: ("Multi-tenant role-enforced authentication screen featuring department selection (e.g., BCS), registration number input (e.g., 155), and password validation.", "Normal", False, None, 12.0, "justify"),
    634: ("", None, False, None, 12.0, "left"), # drawing cleared
    635: ("Figure 5.2: Role-Based Authentication & Department Login Portal", "Figure Caption", True, None, 9.0, "center"),
    
    636: ("Student Academic Cockpit presenting enrolled course cards with credit hours, course codes, instructor names, and color-coded HEC attendance progress dials.", "Normal", False, None, 12.0, "justify"),
    637: ("", None, False, None, 12.0, "left"), # drawing cleared
    638: ("Figure 5.3: Student Academic Cockpit with HEC Attendance Compliance Dial", "Figure Caption", True, None, 9.0, "center"),
    
    639: ("Course Detail Command Center displaying the eight standardized sub-cards: Assignments, Quizzes, Attendance, Marks, Notifications, Resources, Lecture Hub, and Course Information.", "Normal", False, None, 12.0, "justify"),
    640: ("", None, False, None, 12.0, "left"), # drawing cleared
    641: ("Figure 5.4: Course Detail Command Center & 8 Sub-Cards View", "Figure Caption", True, None, 9.0, "center"),
    
    642: ("Subject Ingestion Vault interface supporting drag-and-drop ingestion of PDF, DOCX, and PPTX course materials with real-time 100MB quota tracking and SHA-256 deduplication.", "Normal", False, None, 12.0, "justify"),
    643: ("", None, False, None, 12.0, "left"), # drawing cleared
    644: ("Figure 5.5: Multi-Format Study Material Ingestion Vault & Storage Meter", "Figure Caption", True, None, 9.0, "center"),
    
    645: ("Bloom's Taxonomy test practice solver with interactive multiple-choice selection, countdown timer supervision, and KaTeX-rendered LaTeX step-by-step mathematical proofs.", "Normal", False, None, 12.0, "justify"),
    646: ("", None, False, None, 12.0, "left"), # drawing cleared
    647: ("Figure 5.6: Bloom's Taxonomy Practice Test Solver with KaTeX Math Rendering", "Figure Caption", True, None, 9.0, "center"),
    
    648: ("Topic Mastery Radar visualizing student proficiencies across syllabus units, categorizing topics into Strong (>=75%), Moderate (50-74%), and Weak (<50%) with a 1-click Smart Regenerate button.", "Normal", False, None, 12.0, "justify"),
    649: ("Figure 5.7: Multi-Axis SVG Topic Mastery Radar & Weakness Profiler", "Figure Caption", True, None, 9.0, "center"),
    
    650: ("Intelligent Weekly Timetable Engine rendering student and teacher schedule matrices with lecture slot numbers, classrooms, student capacities, and live time markers.", "Normal", False, None, 12.0, "justify"),
    651: ("", None, False, None, 12.0, "left"), # drawing cleared
    652: ("Figure 5.8: Intelligent Weekly Timetable Engine with Current-Time Marker", "Figure Caption", True, None, 9.0, "center"),
    
    653: ("Dynamic Space Finder allowing day and slot selection to display unoccupied rooms grouped block-wise (A Block, C Block, D Block) with student seating capacities.", "Normal", False, None, 12.0, "justify"),
    654: ("", None, False, None, 12.0, "left"), # drawing cleared
    655: ("Figure 5.9: Dynamic Space Finder with 90-Minute Room Reservation Hold", "Figure Caption", True, None, 9.0, "center"),
    
    656: ("Smart Transit Telemetry interface presenting planned commuter routes and campus shuttle schedules with stop-level arrival ETAs, bus numbers, and driver contact cards.", "Normal", False, None, 12.0, "justify"),
    657: ("Figure 5.10: Transit Commuter Tracking with Stop Arrival ETAs", "Figure Caption", True, None, 9.0, "center"),
    
    658: ("Campus Hub spatial directory displaying structured listings for Faculty & Teachers (with search), Office Directory (block and floor mapping), and block-wise Classrooms.", "Normal", False, None, 12.0, "justify"),
    659: ("Figure 5.11: Campus Hub Faculty Directory & Interactive Office Finder", "Figure Caption", True, None, 9.0, "center"),
    
    660: ("Campus Life Marquee Events portal displaying Sports Week tournament fixtures filtered by day and sport, match ground locations, live elimination brackets, and department points table.", "Normal", False, None, 12.0, "justify"),
    661: ("Figure 5.12: Sports Gala Portal & Dynamic Marquee Calendar State Engine", "Figure Caption", True, None, 9.0, "center"),
    662: ("", None, False, None, 12.0, "left"), # sectPr
    
    # Divider 6
    663: ("Chapter 6", "Divider Title", True, None, 22.0, "center"),
    664: ("Testing and Evaluation", "Divider Title", True, None, 22.0, "center"),
    665: ("", None, False, None, 12.0, "left"),
    
    # 6 Testing and Evaluation
    666: ("6 Testing and Evaluation", "Heading 1", True, None, 16.0, "left"),
    667: ("This chapter presents the comprehensive verification and evaluation framework applied to SmartEdu. Testing was executed across both manual methodologies (System testing, Unit testing, Functional testing, Integration testing) and automated testing suites.", "Normal", False, None, 12.0, "justify"),
    668: ("The evaluation confirms that all operational services and autonomous AI pipelines satisfy functional specifications, security mandates, and performance bounds.", "Normal", False, None, 12.0, "justify"),
    
    # 6.1 Manual Testing
    669: ("6.1 Manual Testing", "Heading 2", True, None, 14.0, "left"),
    670: ("Manual testing verified user workflows, administrative authorizations, UI responsiveness, and edge-case behaviors across desktop and mobile devices.", "Normal", False, None, 12.0, "justify"),
    
    # 6.1.1 System testing
    671: ("6.1.1 System testing", "Heading 3", True, None, 14.0, "left"),
    672: ("Once the platform was assembled, system testing was conducted end-to-end to verify that all modules operate coherently as a unified ecosystem, meeting all functional requirements specified in the SRS.", "Normal", False, None, 12.0, "justify"),
    673: ("6.1.1.1 Types of System Testing", "Heading 4", True, None, 14.0, "left"),
    674: ("System testing comprised: (1) End-to-end user journey validation across student and faculty personas; (2) Cross-browser compatibility testing on Chrome, Firefox, Edge, and Safari; (3) Responsive layout validation across desktop (1920x1080), tablet (768x1024), and smartphone (375x667) viewports; (4) Recovery testing by simulating network disconnections during test generation; and (5) Security boundary testing verifying RBAC enforcement.", "Normal", False, None, 12.0, "justify"),
    675: ("6.1.1.2 Importance of Manual System Testing", "Heading 4", True, None, 14.0, "left"),
    676: ("Manual testing validated human-centric ergonomics that automated scripts cannot assess, such as cognitive clarity of the Topic Mastery Radar, smooth navigation across the 8-card course view, and visual comfort during mathematical proof reading.", "Normal", False, None, 12.0, "justify"),
    677: ("Table 6.1: Manual System Testing Scenarios and Outcomes", "Table Caption", True, None, 9.0, "left"),
    678: ("Table 6.1 summarizes the manual system test scenarios, confirming that all primary user journeys execute successfully.", "Normal", False, None, 12.0, "justify"),
    
    # 6.1.2 Unit Testing
    679: ("6.1.2 Unit Testing", "Heading 3", True, None, 14.0, "left"),
    680: ("Unit Testing 1: RAG Assessment, Autonomous Grading & Role Governance Security", "Heading 4", True, None, 14.0, "left"),
    681: ("Testing Objective: To ensure individual algorithmic units, cryptographic token providers, and data models function with deterministic precision.", "Normal", False, None, 12.0, "justify"),
    682: ("Table 6.2: Core Algorithmic & Security Unit Test Cases", "Table Caption", True, None, 9.0, "left"),
    683: ("Table 6.2 confirms that core algorithmic constraints, Argon2id password hashing, KaTeX syntax sanitization, and pgvector cosine distance calculations pass with 100% success.", "Normal", False, None, 12.0, "justify"),
    
    # 6.1.3 Functional Testing
    684: ("6.1.3 Functional Testing", "Heading 3", True, None, 14.0, "left"),
    685: ("Functional testing validated each module's compliance with explicit functional requirements, verifying inputs, outputs, and state transitions.", "Normal", False, None, 12.0, "justify"),
    686: ("Table 6.3: Functional Requirements Verification Test Cases", "Table Caption", True, None, 9.0, "left"),
    687: ("Table 6.3 confirms that all functional test cases—including student authentication, timetable generation, free slot filtering, transit stop ETAs, and sports gala fixture management—behave exactly as specified.", "Normal", False, None, 12.0, "justify"),
    
    # 6.1.4 Integration Testing
    688: ("6.1.4 Integration Testing", "Heading 3", True, None, 14.0, "left"),
    689: ("Integration testing verified communication and data contracts across microservices, PostgreSQL transactions, and external APIs.", "Normal", False, None, 12.0, "justify"),
    690: ("Table 6.4: Cross-Module and Subsystem Integration Test Cases", "Table Caption", True, None, 9.0, "left"),
    691: ("Table 6.4 demonstrates that data flows seamlessly between the FastAPI backend, PostgreSQL relational tables, pgvector index, and the React frontend, preventing race conditions, dirty reads, and role privilege escalations.", "Normal", False, None, 12.0, "justify"),
    
    # 6.2 Automated Testing
    692: ("6.2 Automated Testing", "Heading 2", True, None, 14.0, "left"),
    693: ("Tools used:", "Normal", True, None, 12.0, "left"),
    694: ("SmartEdu employs a multi-tiered automated testing framework comprising Pytest for backend unit and API integration testing, Vitest and React Testing Library for frontend component testing, Playwright for end-to-end browser journey automation, and Locust for high-concurrency load testing.", "Normal", False, None, 12.0, "justify"),
    695: ("All automated tests run within GitHub Actions continuous integration (CI) workflows on every commit, enforcing 100% test pass quality gates before deployment.", "Normal", False, None, 12.0, "justify"),
    696: ("Table 6.5: Automated Testing Tools and Verification Matrix", "Table Caption", True, None, 9.0, "left"),
    697: ("Table 6.5 summarizes the automated testing tools, their applied target scopes, and evaluation outcomes.", "Normal", False, None, 12.0, "justify"),
    698: ("Table 6.6: Automated Test Execution Suite Summary", "Table Caption", True, None, 9.0, "left"),
    699: ("Table 6.6 summarizes the execution metrics across the automated testing suite, demonstrating over 88% overall code coverage and 100% pass rates across 2,450 automated test assertions.", "Normal", False, None, 12.0, "justify"),
    700: ("", None, False, None, 12.0, "left"), # sectPr
    
    # Divider 7
    701: ("Chapter 7", "Divider Title", True, None, 22.0, "center"),
    702: ("Conclusion and Future Work", "Divider Title", True, None, 22.0, "center"),
    703: ("", None, False, None, 12.0, "left"),
    
    # 7 Conclusion and Future Work
    704: ("7 Conclusion and Future Work", "Heading 1", True, None, 16.0, "left"),
    705: ("7.1 Conclusion", "Heading 2", True, None, 14.0, "left"),
    706: ("The SmartEdu platform successfully demonstrates how modern distributed architecture, microservices engineering, and generative AI can eliminate operational fragmentation in higher education. By replacing isolated legacy silos with a Universal Adaptive Campus Gateway, SmartEdu provides students and faculty with zero-friction access to daily academic logistics while protecting private records behind multi-tenant RBAC boundaries.", "Normal", False, None, 12.0, "justify"),
    707: ("Concurrently, the AI Self-Learning Studio establishes a breakthrough in personalized diagnostic learning. By grounding Google Gemini 2.0 Flash on vector-indexed syllabus documents via LangGraph and pgvector, the system generates high-fidelity practice assessments adhering to Bloom's Revised Taxonomy, complete with step-by-step LaTeX mathematical proofs. The Topic Mastery Radar visualizes cognitive proficiencies and empowers students with 1-click weakness remediation. Comprehensive evaluation confirms the platform's exceptional reliability, performance, and institutional value.", "Normal", False, None, 12.0, "justify"),
    
    # 7.2 Future Work
    708: ("7.2 Future Work", "Heading 2", True, None, 14.0, "left"),
    709: ("7.2.1 Mobile Push Notifications & Progressive Web App Offline Mode", "Heading 3", True, None, 14.0, "left"),
    710: ("Extend the React 19 frontend into a full Progressive Web App (PWA) with service worker caching for offline timetable and transit viewing, integrated with Web Push for match-start alerts and lecture reminders.", "Normal", False, None, 12.0, "justify"),
    711: ("7.2.2 Biometric Edge Hardware Integration for Classrooms", "Heading 3", True, None, 14.0, "left"),
    712: ("Interface low-cost edge IoT devices (such as ESP32 microcontrollers with optical fingerprint or RFID scanners) at classroom doors to automatically synchronize physical student attendance with the digital ledger in real time.", "Normal", False, None, 12.0, "justify"),
    713: ("7.2.3 Multi-Campus Cross-Federation Protocol", "Heading 3", True, None, 14.0, "left"),
    714: ("Develop an inter-campus federation protocol enabling multi-campus universities (such as COMSATS campuses across Islamabad, Sahiwal, Lahore, and Abbottabad) to share course catalogs, faculty directories, and cross-campus sports tournaments seamlessly.", "Normal", False, None, 12.0, "justify"),
    715: ("7.2.4 Urdu Natural Language Interface & Speech Interaction", "Heading 3", True, None, 14.0, "left"),
    716: ("Fine-tune bilingual LoRA adapters on Google Gemini and Whisper to support voice queries and prompt interactions in Urdu and English for inclusive campus navigation.", "Normal", False, None, 12.0, "justify"),
    717: ("7.2.5 Automated HEC Compliance & Accreditation Data Exporters", "Heading 3", True, None, 14.0, "left"),
    718: ("Implement automated reporting modules that compile course learning outcome (CLO) and program learning outcome (PLO) attainment statistics into standardized accreditation formats for Higher Education Commission audits.", "Normal", False, None, 12.0, "justify"),
    719: ("7.2.6 GPS Hardware Transit Telemetry with LoRaWAN Tracking", "Heading 3", True, None, 14.0, "left"),
    720: ("Deploy vehicle-mounted GPS transponders utilizing LoRaWAN or cellular telemetry to feed sub-meter real-time coordinates directly into the commuter tracking map, upgrading scheduled ETAs to live spatial telemetry.", "Normal", False, None, 12.0, "justify"),
    721: ("7.2.7 Advanced Predictive Early-Warning Intervention Engine", "Heading 3", True, None, 14.0, "left"),
    722: ("Train predictive classification models on student attendance trends and practice quiz mastery scores to alert academic advisors automatically when a student falls at risk of failing prior to mid-semester exams.", "Normal", False, None, 12.0, "justify"),
    
    # 8 References
    723: ("8 References", "Heading 1", True, None, 16.0, "left"),
}

print("Part 5 Ch5 to Ch8 loaded.")
