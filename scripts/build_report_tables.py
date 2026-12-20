import re

with open("scripts/perfect_fyp_report.py", "r", encoding="utf-8") as f:
    code = f.read()

# Extract table datasets
def extract_var(pattern, default=""):
    m = re.search(pattern, code, re.DOTALL)
    return m.group(1) if m else default

t1_data_block = extract_var(r'(t1_data = \[.*?\]\n\n    t2_data = \[.*?\]\n\n    t3_data = \[.*?\])')
abbr_data_block = extract_var(r'(abbr_data = \[.*?\])')
t5_data_block = extract_var(r'(t5_data = \[.*?\])')
t6_data_block = extract_var(r'(t6_data = \[.*?\])')
use_cases_block = extract_var(r'(use_cases = \[.*?\]\n\n    for uc_idx, uc in enumerate\(use_cases\):.*?update_table\(t_obj, fields, has_header=False, body_size=9\.5\))')
func_reqs_block = extract_var(r'(func_reqs = \[.*?\]\n\n    for fr_idx, fr in enumerate\(func_reqs\):.*?update_table\(t_obj, fields, has_header=False, body_size=9\.5\))')
t37_data_block = extract_var(r'(t37_data = \[.*?\])')

t43_to_t51_block = extract_var(r'(t43_data = \[.*?update_table\(doc\.tables\[51\], t51_data, has_header=True, header_size=10\.0, body_size=9\.5\))')

# 4-column Table 5.1 (COMSATS Page 13 schema)
t38_data_code = '''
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

out = f'''"""COMSATS FYP Report Generator - All Table Datasets."""

def update_all_report_tables(doc, update_table):
    print("Updating Front Matter Tables 1, 2, 3...")
    {t1_data_block}
    update_table(doc.tables[1], t1_data, has_header=False, body_size=11.0)
    update_table(doc.tables[2], t2_data, has_header=False, body_size=11.0)
    update_table(doc.tables[3], t3_data, has_header=False, body_size=11.0)

    print("Updating Abbreviations Table (Table 4)...")
    {abbr_data_block}
    update_table(doc.tables[4], abbr_data, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Table 1.1 Comparative Analysis (Table 5)...")
    {t5_data_block}
    update_table(doc.tables[5], t5_data, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Table 2.1 Technology Stack (Table 6)...")
    {t6_data_block}
    update_table(doc.tables[6], t6_data, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Tables 3.1 to 3.15 Detailed Use Cases (Tables 7 to 21)...")
    {use_cases_block}

    print("Updating Tables 3.16 to 3.30 Functional Requirements (Tables 22 to 36)...")
    {func_reqs_block}

    print("Updating Table 3.31 Non-Functional Requirements (Table 37)...")
    {t37_data_block}
    update_table(doc.tables[37], t37_data, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Table 5.1 External APIs (Table 38 - 4 columns matching COMSATS Page 13)...")
    {t38_data_code}
    update_table(doc.tables[38], t38_data, has_header=True, header_size=10.0, body_size=9.5)

    print("Updating Chapter 6 Testing Tables & Appendices (Tables 43 to 51)...")
    {t43_to_t51_block}
    print("All report tables successfully updated!")
'''

with open("scripts/report_tables.py", "w", encoding="utf-8") as f:
    f.write(out)

print("Generated scripts/report_tables.py successfully!")
