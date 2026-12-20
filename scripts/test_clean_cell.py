import docx
from docx.shared import Pt

doc = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")
cell = doc.tables[4].rows[0].cells[0]
print("Before cell:", len(cell.paragraphs[0].runs), [r.text for r in cell.paragraphs[0].runs])

p = cell.paragraphs[0]
for r_elem in list(p._element.xpath('./w:r')):
    p._element.remove(r_elem)
for extra_p in list(cell.paragraphs[1:]):
    cell._element.remove(extra_p._element)

r = p.add_run("Abbreviation")
r.font.name = "Arial"
r.font.bold = True
r.font.size = Pt(11.0)

print("After cell:", len(cell.paragraphs[0].runs), [r.text for r in cell.paragraphs[0].runs], "Bold:", r.font.bold, "Font:", r.font.name)
