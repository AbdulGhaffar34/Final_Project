import docx

doc = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

p = doc.paragraphs[142]
hl = p._element.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}hyperlink')
if hl is not None:
    for t_el in hl.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'):
        print("Hyperlink text element:", repr(t_el.text))
        if "MedMind" in t_el.text:
            t_el.text = t_el.text.replace("MedMind", "SmartEdu")
            print("Updated to:", repr(t_el.text))

print("Full P[142] text after update:", repr(p.text))
