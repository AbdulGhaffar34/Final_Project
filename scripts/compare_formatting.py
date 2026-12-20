import docx

orig = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")
curr = docx.Document("SmartEdu_FYP_Final_Report.docx")

print(f"Orig paragraphs: {len(orig.paragraphs)}, Curr paragraphs: {len(curr.paragraphs)}")
print(f"Orig tables: {len(orig.tables)}, Curr tables: {len(curr.tables)}")

# Check style differences
diff_styles = []
for i in range(min(len(orig.paragraphs), len(curr.paragraphs))):
    p_o = orig.paragraphs[i]
    p_c = curr.paragraphs[i]
    if p_o.style.name != p_c.style.name:
        diff_styles.append((i, p_o.style.name, p_c.style.name))

print("Style differences count:", len(diff_styles))
if diff_styles:
    print("Sample style diffs:", diff_styles[:10])

# Check alignment differences
diff_align = []
for i in range(min(len(orig.paragraphs), len(curr.paragraphs))):
    p_o = orig.paragraphs[i]
    p_c = curr.paragraphs[i]
    if p_o.alignment != p_c.alignment:
        diff_align.append((i, p_o.style.name, p_o.alignment, p_c.alignment, p_c.text[:30]))

print("Alignment differences count:", len(diff_align))
if diff_align:
    print("Sample align diffs:", diff_align[:15])

# Check empty paragraphs or paragraphs that lost bolding in Headings
heading_bold_issues = []
for i, p in enumerate(curr.paragraphs):
    if p.style.name.startswith("Heading"):
        is_bold = any(r.font.bold for r in p.runs if r.font.bold is not None)
        # Check if run has explicit bold or if style has bold
        if not is_bold and p.runs:
            heading_bold_issues.append((i, p.style.name, p.text[:40]))

print("Heading bold issues (runs not marked bold):", len(heading_bold_issues))
if heading_bold_issues:
    print("Sample heading bold issues:", heading_bold_issues[:10])

# Check empty runs at start of paragraphs
empty_run_starts = 0
for p in curr.paragraphs:
    if len(p.runs) > 1 and p.runs[0].text == "":
        empty_run_starts += 1
print("Paragraphs with empty run at start:", empty_run_starts)

# Check line spacing differences
spacing_diffs = []
for i in range(min(len(orig.paragraphs), len(curr.paragraphs))):
    p_o = orig.paragraphs[i]
    p_c = curr.paragraphs[i]
    o_ls = p_o.paragraph_format.line_spacing
    c_ls = p_c.paragraph_format.line_spacing
    o_sa = p_o.paragraph_format.space_after
    c_sa = p_c.paragraph_format.space_after
    o_sb = p_o.paragraph_format.space_before
    c_sb = p_c.paragraph_format.space_before
    if (o_ls != c_ls) or (o_sa != c_sa) or (o_sb != c_sb):
        spacing_diffs.append((i, p_o.style.name, (o_ls, o_sa, o_sb), (c_ls, c_sa, c_sb)))
print("Spacing diffs count:", len(spacing_diffs))
