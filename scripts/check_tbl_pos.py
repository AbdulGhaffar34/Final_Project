import docx

orig = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

body = orig._body._element

for t_idx in [39, 40, 41, 42]:
    t_elem = orig.tables[t_idx]._tbl
    idx = body.index(t_elem)
    prev_elem = body[idx - 1]
    next_elem = body[idx + 1]
    
    prev_text = prev_elem.text if hasattr(prev_elem, 'text') else prev_elem.tag
    next_text = next_elem.text if hasattr(next_elem, 'text') else next_elem.tag
    print(f"Table {t_idx} is at body index {idx}:")
    print(f"  Prev element: {prev_elem.tag} | text='{str(prev_text)[:50].strip()}'")
    print(f"  Next element: {next_elem.tag} | text='{str(next_text)[:50].strip()}'")
