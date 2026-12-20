import docx

doc = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

drawings = []
for p_idx, p in enumerate(doc.paragraphs):
    if p._element.xpath('.//w:drawing'):
        drawings.append((p_idx, p.text.strip()))

print('Paragraphs with drawings in doc.paragraphs:', len(drawings))
for idx, text in drawings:
    print(f"P{idx:03d}: text='{text}'")

tbl_drawings = []
for t_idx, t in enumerate(doc.tables):
    for r_idx, r in enumerate(t.rows):
        for c_idx, c in enumerate(r.cells):
            for p_idx, p in enumerate(c.paragraphs):
                if p._element.xpath('.//w:drawing'):
                    tbl_drawings.append((t_idx, r_idx, c_idx, p_idx))
print('Drawings in tables:', len(tbl_drawings))
for td in tbl_drawings:
    print('Table drawing:', td)
