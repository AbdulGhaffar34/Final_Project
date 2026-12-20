import docx

orig = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

fonts_used = set()
for p in orig.paragraphs:
    for r in p.runs:
        if r.font.name:
            fonts_used.add(r.font.name)

for t in orig.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    if r.font.name:
                        fonts_used.add(r.font.name)

print("All explicitly set fonts across entire original template:", fonts_used)
