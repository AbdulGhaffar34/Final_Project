import sys
from pathlib import Path

# We can parse perfect_fyp_report.py with ast or run a dummy mock of doc
import ast

with open("scripts/perfect_fyp_report.py", "r", encoding="utf-8") as f:
    tree = ast.parse(f.read())

main_func = None
for node in tree.body:
    if isinstance(node, ast.FunctionDef) and node.name == "main":
        main_func = node
        break

print("Found main func:", main_func is not None)

# Find all Assign nodes in main_func
table_assigns = {}
for stmt in main_func.body:
    if isinstance(stmt, ast.Assign):
        for target in stmt.targets:
            if isinstance(target, ast.Name) and target.id in [
                "t1_data", "t2_data", "t3_data", "abbr_data", "t5_data", "t6_data",
                "use_cases", "func_reqs", "t37_data", "t43_data", "t44_data",
                "t45_data", "t46_data", "t47_data", "t48_data", "t49_data",
                "t50_data", "t51_data"
            ]:
                # Evaluate the AST value
                table_assigns[target.id] = ast.literal_eval(stmt.value)

print("Extracted tables count:", len(table_assigns))
for k, v in table_assigns.items():
    print(f"- {k}: {len(v)} rows")

# Now author clean report_tables.py using pprint/repr
import pprint

with open("scripts/report_tables.py", "w", encoding="utf-8") as f:
    f.write('"""COMSATS FYP Report Generator - Clean Table Datasets."""\n\n')
    for k, v in table_assigns.items():
        f.write(f"{k} = {pprint.pformat(v, width=120, sort_dicts=False)}\n\n")

    # Write t38_data (4 columns matching COMSATS Page 13)
    t38_code = '''
t38_data = [
    ["Name of API", "Description of API", "Purpose of usage", "List down the function/class name in which it is used"],
    ["Google Gemini 2.0 Flash API", "High-speed multimodal large language model with sub-second reasoning", "Generates Bloom's Taxonomy practice assessments, evaluation rubrics, and LaTeX proofs", "AssessmentGeneratorService.generate_quiz(), RAGService.query_assistant()"],
    ["Google text-embedding-004 API", "Dense 768-dimensional text embedding model optimized for semantic retrieval", "Embeds syllabus units, lecture slide decks, and past paper passages for semantic indexing", "VectorEmbeddingService.embed_chunks(), DocumentIngestionVault.index_document()"],
    ["LangGraph Framework API", "Cyclic multi-node state machine workflow orchestration engine with state persistence", "Orchestrates multi-step assessment generation, distractor auditing, and numerical verification", "AssessmentWorkflow.build_graph(), AssessmentWorkflow.execute_state_machine()"],
    ["pgvector PostgreSQL Extension API", "Vector similarity search extension for relational PostgreSQL", "Executes HNSW/IVFFlat approximate nearest neighbor cosine distance queries over lecture chunks", "VectorRepository.similarity_search(), DocumentChunkRepository.query_vectors()"],
    ["PyMuPDF (fitz) & python-docx API", "High-throughput document layout analysis and binary text extraction engines", "Extracts structured text blocks from uploaded PDF outlines, DOCX notes, and PPTX slide decks", "DocumentIngestionVault.extract_pdf(), DocumentIngestionVault.extract_docx()"],
    ["KaTeX 0.16 API", "High-performance client-side LaTeX mathematical formula rendering engine", "Typesets mathematical derivations, fractions, matrices, and step-by-step proofs in browser DOM", "<LaTeXRenderer equation={...} />, <MathProofDisplay steps={...} />"],
    ["FastAPI & Pydantic v2 API", "Asynchronous high-concurrency Python REST microservice framework", "Exposes OpenAPI documentation endpoints, enforces data contracts, and handles ASGI concurrency", "FastAPI(), APIRouter(), BaseSchema.model_validate()"],
    ["PyJWT & Passlib (Argon2id) API", "Cryptographic JSON Web Token signing and memory-hard password hashing", "Issues RS256 JWT tokens, hashes user credentials, and enforces role permissions", "TokenProvider.create_access_token(), PasswordSecurity.verify_hash()"],
    ["React 19 & TanStack Query 5 API", "Declarative UI component library and asynchronous server state cache manager", "Manages reactive UI state, background revalidation, and optimistic cache invalidations", "useQuery(), useMutation(), queryClient.invalidateQueries()"],
    ["Lucide React Iconography API", "Unified scalable vector graphics (SVG) iconography library", "Renders standardized accessible icons across all 8 modules of the Universal Gateway", "<Icon name='GraduationCap' />, <Icon name='Bus' />"],
    ["Recharts Data Visualization API", "Composable SVG charting library built on React components", "Renders multi-axis cognitive topic mastery radar charts and student performance metrics", "<RadarChart />, <PolarGrid />, <Radar dataKey='mastery' />"]
]
'''
    f.write(t38_code + "\n\n")

    f.write('''
def update_all_report_tables(doc, update_table):
    print("Updating Front Matter Tables 1, 2, 3...")
    update_table(doc.tables[1], t1_data, has_header=False, body_size=11.0)
    update_table(doc.tables[2], t2_data, has_header=False, body_size=11.0)
    update_table(doc.tables[3], t3_data, has_header=False, body_size=11.0)

    print("Updating Abbreviations Table (Table 4)...")
    update_table(doc.tables[4], abbr_data, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Table 1.1 Comparative Analysis (Table 5)...")
    update_table(doc.tables[5], t5_data, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Table 2.1 Technology Stack (Table 6)...")
    update_table(doc.tables[6], t6_data, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Tables 3.1 to 3.15 Detailed Use Cases (Tables 7 to 21)...")
    for uc_idx, uc in enumerate(use_cases):
        t_idx = 7 + uc_idx
        if t_idx < len(doc.tables):
            t_obj = doc.tables[t_idx]
            fields = [
                ["Field", "Description"],
                ["Use Case ID", uc[0]],
                ["Use Case Name", uc[1]],
                ["Primary Actor", uc[2]],
                ["Preconditions", uc[3]],
                ["Trigger", uc[4]],
                ["Main Success Scenario", uc[5]],
                ["Postconditions", uc[6]]
            ]
            update_table(t_obj, fields, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Tables 3.16 to 3.30 Functional Requirements (Tables 22 to 36)...")
    for fr_idx, fr in enumerate(func_reqs):
        t_idx = 22 + fr_idx
        if t_idx < len(doc.tables):
            t_obj = doc.tables[t_idx]
            fields = [
                ["Field", "Specification"],
                ["Requirement ID", fr[0]],
                ["Module / Subsystem", fr[1]],
                ["Statement of Requirement", fr[2]],
                ["Input / Precondition", fr[3]],
                ["Processing / Business Logic", fr[4]],
                ["Output / Postcondition", fr[5]],
                ["Verification Method", fr[6]]
            ]
            update_table(t_obj, fields, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Table 3.31 Non-Functional Requirements (Table 37)...")
    update_table(doc.tables[37], t37_data, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Table 5.1 External APIs (Table 38 - 4 columns matching COMSATS Page 13)...")
    update_table(doc.tables[38], t38_data, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Chapter 6 Testing Tables & Appendices (Tables 43 to 51)...")
    update_table(doc.tables[43], t43_data, has_header=True, header_size=10.0, body_size=9.0)
    update_table(doc.tables[44], t44_data, has_header=True, header_size=10.0, body_size=9.0)
    update_table(doc.tables[45], t45_data, has_header=True, header_size=10.0, body_size=9.0)
    update_table(doc.tables[46], t46_data, has_header=True, header_size=10.0, body_size=9.0)
    update_table(doc.tables[47], t47_data, has_header=True, header_size=10.0, body_size=9.0)
    update_table(doc.tables[48], t48_data, has_header=True, header_size=10.0, body_size=9.0)
    update_table(doc.tables[49], t49_data, has_header=True, header_size=10.0, body_size=9.0)
    update_table(doc.tables[50], t50_data, has_header=True, header_size=10.0, body_size=9.0)
    update_table(doc.tables[51], t51_data, has_header=True, header_size=10.0, body_size=9.0)

    print("All report tables successfully updated!")
''')

print("Created scripts/report_tables.py via AST extraction!")
