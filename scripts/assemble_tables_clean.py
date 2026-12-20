with open("scripts/perfect_fyp_report.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

def get_block(start_idx, end_idx):
    res = []
    for l in lines[start_idx:end_idx+1]:
        # Filter out set_clean_para calls
        if "set_clean_para(" in l:
            continue
        res.append(l)
    return "".join(res)

b_t1_t3 = get_block(162, 290)
b_abbr = get_block(295, 356)
b_t5 = get_block(606, 620)
b_t6 = get_block(723, 739)
b_use_cases = get_block(786, 830)
b_func_reqs = get_block(832, 864)
b_t37 = get_block(871, 882)
b_t43_t51 = get_block(1092, 1342)

t38_block = '''
    print("Updating Table 5.1 External APIs (Table 38 - 4 columns matching COMSATS Page 13)...")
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
    update_table(doc.tables[38], t38_data, has_header=True, header_size=10.0, body_size=9.5)
'''

content = f'''"""COMSATS FYP Report Generator - All Table Datasets."""

def update_all_report_tables(doc, update_table):
    print("Updating Front Matter Tables 1, 2, 3...")
{b_t1_t3}

    print("Updating Abbreviations Table (Table 4)...")
{b_abbr}

    print("Updating Table 1.1 Comparative Analysis (Table 5)...")
{b_t5}

    print("Updating Table 2.1 Technology Stack (Table 6)...")
{b_t6}

    print("Updating Tables 3.1 to 3.15 Detailed Use Cases (Tables 7 to 21)...")
{b_use_cases}

    print("Updating Tables 3.16 to 3.30 Functional Requirements (Tables 22 to 36)...")
{b_func_reqs}

    print("Updating Table 3.31 Non-Functional Requirements (Table 37)...")
{b_t37}

{t38_block}

    print("Updating Chapter 6 Testing Tables & Appendices (Tables 43 to 51)...")
{b_t43_t51}

    print("All report tables successfully updated!")
'''

with open("scripts/report_tables.py", "w", encoding="utf-8") as f:
    f.write(content)

print("scripts/report_tables.py successfully assembled cleanly!")
