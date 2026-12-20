import docx

doc = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

def update_toc_entry(p, new_title: str):
    hl = p._element.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}hyperlink')
    if hl is not None:
        for t_el in hl.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'):
            if t_el.text and not t_el.text.strip().isdigit():
                t_el.text = new_title
                return
    for r in p.runs:
        if r.text and not r.text.strip().isdigit():
            r.text = new_title
            return

# Test on a few entries
update_toc_entry(doc.paragraphs[142], "Figure 3.1: Use Case Diagram for SmartEdu")
update_toc_entry(doc.paragraphs[143], "Figure 4.1: Six-Tier Distributed System Architecture of SmartEdu")
update_toc_entry(doc.paragraphs[161], "Table 1.1: Comparative Analysis of Institutional LMS vs. SmartEdu")

print("P[142]:", repr(doc.paragraphs[142].text))
print("P[143]:", repr(doc.paragraphs[143].text))
print("P[161]:", repr(doc.paragraphs[161].text))
