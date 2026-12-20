import docx

orig = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

def check_doc_fonts(doc):
    p_fonts = {}
    for p in doc.paragraphs:
        s = p.style.name
        for r in p.runs:
            f = r.font.name
            sz = r.font.size.pt if r.font.size else None
            key = (s, f, sz)
            p_fonts[key] = p_fonts.get(key, 0) + 1
    return p_fonts

orig_fonts = check_doc_fonts(orig)
print("Top font/size combinations in orig paragraphs:")
for k, v in sorted(orig_fonts.items(), key=lambda x: x[1], reverse=True)[:25]:
    print(f"  Style: {k[0]:15s} | Run font: {str(k[1]):15s} | Size: {str(k[2]):6s} | Count: {v}")
