import docx

orig = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

def print_p_details(idx):
    p = orig.paragraphs[idx]
    print(f"=== Paragraph {idx} ({p.style.name}) ===")
    print("  Text:", p.text)
    print("  Alignment:", p.alignment)
    print("  pPr XML:", p._element.pPr.xml if p._element.pPr is not None else None)
    for i, r in enumerate(p.runs):
        print(f"  Run {i}: '{r.text}', font={r.font.name}, sz={r.font.size.pt if r.font.size else None}, b={r.font.bold}, i={r.font.italic}")

print_p_details(245) # Table Caption
print_p_details(334) # Figure Caption
print_p_details(632) # Figure 5.1 in orig
print_p_details(649) # Figure 5.7 in orig
print_p_details(657) # Figure 5.10 in orig
