"""Comprehensive COMSATS FYP Report Generator for SmartEdu.

Part 1: Text definitions and paragraph map.
"""
# We will define the complete paragraph dictionary mapping p_idx -> (text, style, bold, italic, size_pt, align)
# and all table datasets.

FRONT_MATTER_PARAS = {
    # Page 1: Cover Page (Strictly matching original template typography & vertical spacing)
    0: ("SmartEdu", "Normal", True, False, 22.0, "center", 40.0, 4.0),
    1: ("An Enterprise-Scale Distributed Academic Platform with Universal Campus Gateway,", "Normal", True, False, 14.0, "center", 0.0, 0.0),
    2: ("Autonomous Gemini RAG Self-Learning Studio, and Integrated Institutional Governance", "Normal", True, False, 14.0, "center", 0.0, 30.0),
    3: ("A project presented to", "Normal", True, False, 14.0, "center", 0.0, 0.0),
    4: ("COMSATS University Islamabad, Sahiwal Campus", "Normal", True, False, 14.0, "center", 0.0, 40.0),
    5: ("In partial fulfillment", "Normal", True, False, 14.0, "center", 0.0, 0.0),
    6: ("of the requirement for the degree of", "Normal", True, False, 14.0, "center", 0.0, 40.0),
    7: ("Bachelor of Science in Computer Science (2023–2027)", "Normal", True, True, 18.0, "center", 0.0, 40.0),
    8: ("By", "Normal", True, False, 14.0, "center", 0.0, 26.0),
    9: ("", "Normal", False, False, 12.0, "left", 0.0, 0.0), # sectPr (Page 1 end)

    # Page 2: Declaration
    10: ("DECLARATION", "Front Title", True, False, 22.0, "center", 18.0, 12.0),
    11: ("We hereby declare that this software, neither whole nor as a part has been copied out from any source. It is further declared that we have developed this software and accompanied report entirely on the basis of our personal efforts. If any part of this project is proved to be copied out from any source or found to be reproduction of some other, we will stand by the consequences. No portion of the work presented has been submitted for any application for any other degree or qualification of this or any other university or institute of learning.", "Normal", False, False, 12.0, "justify", 0.0, 12.0),
    12: ("", "Normal", False, False, 12.0, "left", 0.0, 0.0),
    13: ("", "Normal", False, False, 12.0, "left", 0.0, 0.0), # (Page 2 end)

    # Page 3: Certificate of Approval
    14: ("CERTIFICATE OF APPROVAL", "Front Title", True, False, 22.0, "center", 18.0, 12.0),
    15: ("This is to certify that the final year project of BS (CS) “SmartEdu” was developed by ALI HASSAN (CIIT/SP23-BCS-000/SWL), SABA MUSTAFA (CIIT/SP23-BCS-000/SWL), under the supervision of “Ms. SAMRA FIRDOUS” and that in her opinion it is fully adequate, in scope and quality, for the degree of Bachelor of Science in Computer Science.", "Normal", False, False, 12.0, "justify", 0.0, 12.0),
    16: ("_____________________________", "Normal", False, False, 11.0, "center", 26.0, 0.0),
    17: ("Supervisor", "Normal", True, False, 11.0, "center", 0.0, 0.0),
    18: ("Ms. Samra Firdous", "Normal", True, False, 12.0, "center", 0.0, 0.0),
    19: ("Lecturer / FYP Supervisor", "Normal", False, False, 11.0, "center", 0.0, 0.0),
    20: ("Department of Computer Science", "Normal", False, False, 11.0, "center", 0.0, 0.0),
    21: ("COMSATS University Islamabad, Sahiwal Campus", "Normal", False, False, 11.0, "center", 0.0, 0.0),
    22: ("_____________________________", "Normal", False, False, 11.0, "center", 26.0, 0.0),
    23: ("External Examiner", "Normal", True, False, 11.0, "center", 0.0, 0.0),
    24: ("Dr.", "Normal", False, False, 11.0, "center", 0.0, 0.0),
    25: ("External Examiner Designation", "Normal", False, False, 11.0, "center", 0.0, 0.0),
    26: ("Department of Computer Science", "Normal", False, False, 11.0, "center", 0.0, 0.0),
    27: ("COMSATS University Islamabad", "Normal", False, False, 11.0, "center", 0.0, 0.0),
    28: ("_____________________________", "Normal", False, False, 11.0, "center", 26.0, 0.0),
    29: ("Head of Department", "Normal", True, False, 11.0, "center", 0.0, 0.0),
    30: ("Dr. Zafar Iqbal Roy", "Normal", True, False, 12.0, "center", 0.0, 0.0),
    31: ("Associate Professor / Incharge Department of Computer Science", "Normal", False, False, 11.0, "center", 0.0, 0.0),
    32: ("Department of Computer Science, COMSATS University Islamabad, Sahiwal Campus", "Normal", False, False, 11.0, "center", 0.0, 0.0),
    33: ("Executive Summary", "Front Title", True, None, 22.0, "center"),
    34: ("Modern higher education institutions face acute operational fragmentation and pedagogical limitations caused by isolated, legacy software silos. Campus portals, class schedules, room allocation tools, commuter transit logistics, sports event operations, and student self-assessment frameworks typically operate as disconnected applications. This fragmentation causes schedule conflicts, inefficient classroom utilization, transit unpredictability, and severe administrative overhead. Concurrently, students lack grounded, personalized diagnostic self-learning tools capable of analyzing syllabus materials and evaluating knowledge gaps.", "Normal", False, None, 12.0, "justify"),
    35: ("SmartEdu addresses these challenges through an enterprise-grade, multi-tenant distributed academic ecosystem engineered around a Universal Adaptive Campus Gateway. The platform provides seamless, zero-friction discovery across eight primary operational modules: Student Academic Cockpit with course command centers, Intelligent Weekly Timetable Engine, Dynamic Space Finder with block-wise room availability, Smart Transit Commuter Telemetry with stop-by-stop ETAs, Campus Hub Spatial Directory, Marquee Events & Sports Gala Tournament Engine, Dedicated Faculty Portal, and an Autonomous AI Self-Learning & Adaptive Assessment Studio.", "Normal", False, None, 12.0, "justify"),
    36: ("The AI Self-Learning Studio leverages Google Gemini 2.0 Flash, text-embedding-004, LangGraph cyclical state machines, and PostgreSQL with pgvector. It features a Subject Ingestion Vault that parses syllabi, lecture slides, and past papers (.pdf, .docx, .pptx) with SHA-256 deduplication. The multi-node LangGraph pipeline generates curriculum-grounded assessments adhering to Bloom's Revised Taxonomy, complete with KaTeX-rendered LaTeX step-by-step mathematical proofs. Student diagnostic results are visualized through SVG Topic Mastery Radars (categorizing proficiency into Strong ≥75%, Moderate 50–74%, Weak <50%), accompanied by 1-click weakness-remediating test regeneration.", "Normal", False, None, 12.0, "justify"),
    37: ("Architected with FastAPI, PostgreSQL 16, React 19, and Tailwind CSS, SmartEdu enforces role-based access control (RBAC), RS256 JWT security, memory-hard Argon2id hashing, and tamper-evident audit logging. The platform underwent comprehensive validation through unit testing, functional verification, multi-module integration testing, and automated test suites, proving exceptional performance, fault-tolerant reliability, and pedagogical efficacy.", "Normal", False, None, 12.0, "justify"),
    38: ("Acknowledgment", "Front Title", True, None, 22.0, "center"),
    39: ("All praise is to Almighty Allah, the Most Merciful and Most Beneficent, who bestowed upon us a minute portion of His boundless knowledge, wisdom, and perseverance, enabling us to successfully accomplish this challenging final year project.", "Normal", False, None, 12.0, "justify"),
    40: ("We are profoundly indebted to our esteemed project supervisor, Ms. Samra Firdous, Lecturer, Department of Computer Science, COMSATS University Islamabad, Sahiwal Campus. Her intellectual mentorship, rigorous academic critique, continuous encouragement, and invaluable technical guidance throughout every sprint were instrumental in shaping this platform.", "Normal", False, None, 12.0, "justify"),
    41: ("We express our sincere gratitude to Dr. Zafar Iqbal Roy, Associate Professor and Incharge Department of Computer Science, and the entire faculty of COMSATS University Islamabad, Sahiwal Campus, for providing an intellectually stimulating environment and solid educational foundation during our BS Computer Science degree.", "Normal", False, None, 12.0, "justify"),
    42: ("Finally, we dedicate our deepest gratitude to our beloved parents and families, whose unconditional sacrifices, prayers, moral support, and endless encouragement have been our guiding light throughout our academic journey.", "Normal", False, None, 12.0, "justify"),
    43: ("Ali Hassan & Saba Mustafa", "Normal", True, None, 12.0, "right"),
    44: ("Abbreviations", "Front Title", True, None, 22.0, "center"),
    45: ("Table of Contents", "Front Title", True, None, 22.0, "center"),
}

print("Part 1 front matter paras loaded.")
