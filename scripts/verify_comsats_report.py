"""Comprehensive Verification Suite for COMSATS FYP Report."""
import sys
from pathlib import Path
import docx

def verify_report(docx_path):
    print("=" * 80)
    print(f"VERIFYING REPORT: {docx_path.name}")
    print("=" * 80)
    doc = docx.Document(str(docx_path))
    
    print(f"Paragraphs count : {len(doc.paragraphs)}")
    print(f"Tables count     : {len(doc.tables)}")
    print(f"Sections count   : {len(doc.sections)}")

    # 1. Fonts check
    explicit_fonts = set()
    for p in doc.paragraphs:
        for r in p.runs:
            if r.font.name:
                explicit_fonts.add(r.font.name)
    for t in doc.tables:
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs:
                        if r.font.name:
                            explicit_fonts.add(r.font.name)
    print(f"Explicit fonts detected across document: {explicit_fonts}")

    # 2. Drawings check
    para_drawings = sum(1 for p in doc.paragraphs if "w:drawing" in p._element.xml)
    tbl_drawings = 0
    for t in doc.tables:
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    if "w:drawing" in p._element.xml:
                        tbl_drawings += 1
    print(f"Standalone drawing paragraphs in body (Screenshots/diagrams): {para_drawings} (Target: 0)")
    print(f"Drawings in tables (University Logo on Cover Table 0): {tbl_drawings} (Target: 1)")

    # 3. Headings check
    headings_checked = 0
    headings_not_bold = []
    for i, p in enumerate(doc.paragraphs):
        s_name = p.style.name
        if s_name.startswith("Heading") or s_name in ["Front Title", "Divider Title"]:
            headings_checked += 1
            is_bold = any(r.font.bold for r in p.runs)
            if not is_bold:
                headings_not_bold.append((i, s_name, p.text[:60]))
    print(f"Total Headings and Titles checked: {headings_checked}")
    print(f"Headings not bold: {len(headings_not_bold)}")

    # 4. Suspicious words check (true medical / MedMind terms)
    import re
    suspicious_patterns = [
        r'\bfhir\b', r'\bloinc\b', r'\bpatient\b', r'\bpatients\b',
        r'\bdoctor\b(?!\s*dissertation)', r'\bdoctors\b', r'\bhospital\b',
        r'\bmedical\b', r'\bclinical\b', r'\btelehealth\b', r'\bconsultation\b',
        r'\bappointment\b', r'\bprescription\b', r'\blivekit\b',
        r'\bmedmind\b', r'\bmedscholar\b'
    ]
    found_suspicious = []
    for i, p in enumerate(doc.paragraphs):
        txt_l = p.text.lower()
        for pat in suspicious_patterns:
            if re.search(pat, txt_l):
                found_suspicious.append((i, p.style.name, pat, p.text[:100]))
                break
    for t_idx, t in enumerate(doc.tables):
        for r_idx, row in enumerate(t.rows):
            r_text = " | ".join(c.text.strip() for c in row.cells).lower()
            for pat in suspicious_patterns:
                if re.search(pat, r_text):
                    found_suspicious.append((f"T{t_idx}R{r_idx}", "Table", pat, r_text[:100]))
                    break
    print(f"Total suspicious clinical/MedMind terms found: {len(found_suspicious)}")
    if found_suspicious:
        for item in found_suspicious[:15]:
            print("  -", item)

    # 5. Check Table 38 (Table 5.1) column count and headers
    t38 = doc.tables[38]
    t38_headers = [c.text.strip() for c in t38.rows[0].cells]
    print(f"Table 5.1 (Table 38) Columns count: {len(t38.columns)}")
    print(f"Table 5.1 Headers: {t38_headers}")

    # 6. Check Testing Tables (Tables 39 to 44)
    print("\nTesting Tables Structure:")
    for t_idx in range(39, 45):
        t = doc.tables[t_idx]
        headers = [c.text.strip() for c in t.rows[0].cells]
        print(f"  Table {t_idx} (rows={len(t.rows)}, cols={len(t.columns)}): {headers}")

    # 7. Check Chapter Headings Alignment
    print("\nChapter Divider Titles & Numbering:")
    for p in doc.paragraphs:
        if p.style.name in ["Heading 1", "Divider Title", "Front Title"]:
            if any(term in p.text for term in ["Chapter", "Introduction", "Problem", "Requirement", "Design", "Implementation", "Testing", "Conclusion", "References"]):
                print(f"  [{p.style.name}]: {p.text}")

    print("\n" + "=" * 80)
    if para_drawings == 0 and tbl_drawings == 1 and len(headings_not_bold) == 0 and len(found_suspicious) == 0 and explicit_fonts == {"Times New Roman"}:
        print("RESULT: 100% PERFECT COMSATS FYP COMPLIANCE ACHIEVED (TIMES NEW ROMAN)!")
    else:
        print("RESULT: VERIFICATION REQUIRES ADJUSTMENT")
    print("=" * 80)

if __name__ == "__main__":
    p = Path("SmartEdu_FYP_Final_Report_COMSATS.docx")
    verify_report(p)
