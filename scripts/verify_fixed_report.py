import docx

doc = docx.Document("SmartEdu_FYP_Final_Report_Fixed.docx")

print("=== VERIFYING FIXED REPORT ===")
print("Paragraph count :", len(doc.paragraphs))
print("Table count     :", len(doc.tables))
print("Section count   :", len(doc.sections))

# 1. Fonts check
fonts_found = set()
for p in doc.paragraphs:
    for r in p.runs:
        if r.font.name:
            fonts_found.add(r.font.name)

for t in doc.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    if r.font.name:
                        fonts_found.add(r.font.name)
print("Explicit fonts found across entire document:", fonts_found)

# 2. Check drawings
drawings_in_p = sum(1 for p in doc.paragraphs if "w:drawing" in p._element.xml)
drawings_in_t = sum(1 for t in doc.tables if "w:drawing" in t._element.xml)
print("Drawings in paragraphs (must be 0):", drawings_in_p)
print("Drawings in tables (must be 1 for COMSATS logo):", drawings_in_t)

# 3. Check Headings bold & font
headings = [p for p in doc.paragraphs if p.style.name.startswith("Heading")]
print(f"Total Headings: {len(headings)}")
headings_not_bold = [p.text for p in headings if not any(r.font.bold for r in p.runs)]
print(f"Headings not bold (must be 0): {len(headings_not_bold)}")

# 4. Check Figure Captions
fig_captions = [p.text for p in doc.paragraphs if p.style.name == "Figure Caption" or p.text.startswith("Figure ")]
print(f"\nTotal Figure Captions found: {len(fig_captions)}")
for fc in fig_captions:
    print("  ", fc)

# 5. Check Table Captions
table_captions = [p.text for p in doc.paragraphs if p.style.name == "Table Caption" or p.text.startswith("Table 1.1") or p.text.startswith("Table 2.1") or p.text.startswith("Table 5.1")]
print(f"\nSample Table Captions: {table_captions[:5]}")

# 6. Check student metadata and remnants
full_text = []
for p in doc.paragraphs:
    if p.text.strip():
        full_text.append(p.text)
for t in doc.tables:
    for row in t.rows:
        for c in row.cells:
            if c.text.strip():
                full_text.append(c.text)
blob = " ".join(full_text)

print("\n=== METADATA AUDIT ===")
print("Ali Hassan present      :", "Ali Hassan" in blob)
print("Saba Mustafa present    :", "Saba Mustafa" in blob)
print("Ms. Samra Firdous       :", "Samra Firdous" in blob)
print("Dr. Zafar Iqbal Roy     :", "Dr. Zafar Iqbal Roy" in blob)
print("SmartEdu present        :", "SmartEdu" in blob)
print("MedMind remnants        :", blob.count("MedMind"))
print("Abdul remnants          :", blob.count("Abdul"))
print("Tariq remnants          :", blob.count("Tariq"))
print("Hospital remnants       :", blob.count("Hospital"))
print("Patient remnants        :", blob.count("Patient"))
print("Biomarker remnants      :", blob.count("Biomarker"))

# 7. Check empty leading runs
empty_run_starts = 0
for p in doc.paragraphs:
    if len(p.runs) > 1 and p.runs[0].text == "":
        empty_run_starts += 1
print("\nEmpty runs at start of paragraphs (must be 0):", empty_run_starts)

print("\n=== VERIFICATION COMPLETE ===")
