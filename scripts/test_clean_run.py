import docx
from docx.shared import Pt

doc = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")
p = doc.paragraphs[208]
print("Before:", len(p.runs), [r.text for r in p.runs])

for r_elem in list(p._element.xpath('./w:r')):
    p._element.remove(r_elem)

r = p.add_run("1 Introduction")
r.font.name = "Arial"
r.font.bold = True
r.font.size = Pt(16.0)

print("After:", len(p.runs), [r.text for r in p.runs], "Bold:", r.font.bold, "Font:", r.font.name)
