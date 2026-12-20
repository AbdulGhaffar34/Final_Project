import docx

orig = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

fig_indices = [333, 334, 426, 427, 444, 445, 465, 466, 480, 481, 485, 486]
for idx in fig_indices:
    p = orig.paragraphs[idx]
    has_drawing = 'w:drawing' in p._element.xml
    print(f"P[{idx}] ({p.style.name}) drawing={has_drawing}: '{p.text[:60]}'")
