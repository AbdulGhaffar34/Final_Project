import docx

doc = docx.Document("SmartEdu_FYP_Final_Report.docx")
orig = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

empty_indices = [i for i, p in enumerate(doc.paragraphs) if not p.text.strip()]
print(f"Total empty paragraphs in doc: {len(empty_indices)}")
print(f"Total empty paragraphs in orig: {len([i for i, p in enumerate(orig.paragraphs) if not p.text.strip()])}")

for idx in empty_indices:
    orig_txt = orig.paragraphs[idx].text.strip()[:40] if idx < len(orig.paragraphs) else "N/A"
    prev_txt = doc.paragraphs[idx-1].text.strip()[:35] if idx > 0 else "START"
    next_txt = doc.paragraphs[idx+1].text.strip()[:35] if idx < len(doc.paragraphs)-1 else "END"
    p_style = doc.paragraphs[idx].style.name
    print(f"P{idx:03d} [{p_style}]: orig=\"{orig_txt}\" | prev=\"{prev_txt}\" | next=\"{next_txt}\"")
