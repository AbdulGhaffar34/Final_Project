import docx

doc = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")
print("Total tables in original template:", len(doc.tables))
for i in range(len(doc.tables)):
    t = doc.tables[i]
    cell_text = t.cell(0, 0).text.strip()[:40] if len(t.rows) > 0 and len(t.columns) > 0 else "EMPTY"
    print(f"Table {i:02d}: {len(t.rows):2d}x{len(t.columns):2d} | '{cell_text}'")
