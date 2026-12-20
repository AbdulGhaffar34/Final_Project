import docx

orig = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")
curr = docx.Document("SmartEdu_FYP_Final_Report.docx")

print("Checking table formatting...")
for t_idx in [1, 2, 3, 4, 5, 6, 7, 22, 37, 38, 43, 49, 50, 51]:
    t_o = orig.tables[t_idx]
    t_c = curr.tables[t_idx]
    
    # check row counts
    print(f"\nTable {t_idx}: Orig rows={len(t_o.rows)}, Curr rows={len(t_c.rows)}")
    
    # check cell 0,0 in orig vs curr
    p_o = t_o.rows[0].cells[0].paragraphs[0]
    p_c = t_c.rows[0].cells[0].paragraphs[0]
    
    runs_o = [(r.text[:20], r.font.name, r.font.size.pt if r.font.size else None, r.font.bold) for r in p_o.runs]
    runs_c = [(r.text[:20], r.font.name, r.font.size.pt if r.font.size else None, r.font.bold) for r in p_c.runs]
    
    print(f"  Orig cell[0,0] text='{p_o.text[:30]}' style='{p_o.style.name}' runs={runs_o}")
    print(f"  Curr cell[0,0] text='{p_c.text[:30]}' style='{p_c.style.name}' runs={runs_c}")
