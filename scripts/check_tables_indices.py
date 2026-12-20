import docx

orig = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

print("Checking table indices:")
for idx in [38, 39, 40, 41, 42, 43]:
    t = orig.tables[idx]
    print(f"Table {idx}: rows={len(t.rows)}, cols={len(t.rows[0].cells)} | Text snippet: {t.rows[0].cells[0].text[:50].strip()}")
