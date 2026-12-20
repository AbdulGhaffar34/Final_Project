import docx
from docx.oxml import parse_xml

orig = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")
curr = docx.Document("SmartEdu_FYP_Final_Report.docx")

def inspect_p(doc, idx, label):
    if idx >= len(doc.paragraphs):
        return
    p = doc.paragraphs[idx]
    print(f"[{label}] P[{idx}] Style: '{p.style.name}' Text: '{p.text[:40]}'")
    pPr = p._element.pPr
    if pPr is not None:
        pPr_str = pPr.xml.replace("\n", " ").strip()
        print(f"   pPr: {pPr_str[:200]}")
    for r_i, r in enumerate(p.runs[:3]):
        rPr = r._element.rPr
        rPr_str = rPr.xml.replace("\n", " ").strip() if rPr is not None else "None"
        print(f"   Run[{r_i}] ('{r.text[:25]}'): {rPr_str[:200]}")

print("--- COVER TITLE (P[0]) ---")
inspect_p(orig, 0, "ORIG")
inspect_p(curr, 0, "CURR")

print("\n--- HEADING 1 (P[208]) ---")
inspect_p(orig, 208, "ORIG")
inspect_p(curr, 208, "CURR")

print("\n--- BODY TEXT (P[209]) ---")
inspect_p(orig, 209, "ORIG")
inspect_p(curr, 209, "CURR")

print("\n--- FIGURE CAPTION (P[334]) ---")
inspect_p(orig, 334, "ORIG")
inspect_p(curr, 334, "CURR")

print("\n--- TABLE CAPTION (P[245]) ---")
inspect_p(orig, 245, "ORIG")
inspect_p(curr, 245, "CURR")

print("\n--- TABLE CELL (Table 4 cell 0,0) ---")
c_orig = orig.tables[4].rows[0].cells[0]
c_curr = curr.tables[4].rows[0].cells[0]
print("ORIG cell:", c_orig.paragraphs[0]._element.xml[:200])
print("CURR cell:", c_curr.paragraphs[0]._element.xml[:200])
