import docx

doc_fixed = docx.Document("SmartEdu_FYP_Final_Report_COMSATS.docx")
doc_orig = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

print("=== CHECKING DIFFERENCES AND FORMATTING ISSUES ===")

# 1. Check Paragraph counts and Empty lines
print("\n--- 1. Paragraph counts & Spacing ---")
print("Original paragraphs:", len(doc_orig.paragraphs))
print("Fixed paragraphs:", len(doc_fixed.paragraphs))

empty_fixed = [i for i, p in enumerate(doc_fixed.paragraphs) if not p.text.strip()]
print(f"Empty paragraphs in Fixed: {len(empty_fixed)}")

# Look at where empty paragraphs are in Fixed:
by_chapter = {}
for idx in empty_fixed:
    ch = "Front" if idx < 205 else f"Ch{(idx-205)//60 + 1}"
    by_chapter[ch] = by_chapter.get(ch, 0) + 1
print("Empty paragraphs distribution:", by_chapter)

# 2. Check Line Spacing, Space Before, Space After
print("\n--- 2. Paragraph Spacing & Formatting ---")
line_spacings = set()
space_befores = set()
space_afters = set()
for p in doc_fixed.paragraphs:
    pf = p.paragraph_format
    line_spacings.add(pf.line_spacing)
    space_befores.add(pf.space_before)
    space_afters.add(pf.space_after)
print("Line spacings in doc_fixed:", line_spacings)
print("Space before in doc_fixed:", space_befores)
print("Space after in doc_fixed:", space_afters)

# Compare with doc_orig
line_spacings_orig = set()
space_befores_orig = set()
space_afters_orig = set()
for p in doc_orig.paragraphs:
    pf = p.paragraph_format
    line_spacings_orig.add(pf.line_spacing)
    space_befores_orig.add(pf.space_before)
    space_afters_orig.add(pf.space_after)
print("Line spacings in doc_orig:", line_spacings_orig)
print("Space before in doc_orig:", space_befores_orig)
print("Space after in doc_orig:", space_afters_orig)

# 3. Check Table Captions vs Figure Captions
print("\n--- 3. Captions Audit ---")
for i, p in enumerate(doc_fixed.paragraphs):
    if p.text.startswith("Figure ") or p.text.startswith("Table "):
        print(f"P{i:03d} [{p.style.name}]: align={p.alignment}, text={p.text[:60]}")

# 4. Check Table widths and column alignments
print("\n--- 4. Tables Audit ---")
for t_idx, t in enumerate(doc_fixed.tables):
    rows = len(t.rows)
    cols = len(t.columns) if hasattr(t, 'columns') and len(t.columns) > 0 else len(t.rows[0].cells)
    col_widths = []
    for c in t.rows[0].cells:
        col_widths.append(c.width)
    if None in col_widths or any(w == 0 for w in col_widths):
        print(f"WARNING: Table {t_idx} has invalid cell widths: {col_widths}")

# 5. Check Headings numbering and hierarchy
print("\n--- 5. Heading hierarchy audit ---")
prev_level = 0
for i, p in enumerate(doc_fixed.paragraphs):
    if p.style.name.startswith("Heading"):
        try:
            level = int(p.style.name.replace("Heading ", "").replace("heading ", ""))
            if level > prev_level + 1 and prev_level != 0:
                print(f"HIERARCHY GAP: P{i:03d} jumped from Heading {prev_level} to Heading {level}: '{p.text}'")
            prev_level = level
        except Exception:
            pass

# 6. Check Cover Page and Declaration layout
print("\n--- 6. Cover page & Front matter layout ---")
for i in range(15):
    p = doc_fixed.paragraphs[i]
    print(f"P{i:02d} [{p.style.name}]: text={repr(p.text)}")
