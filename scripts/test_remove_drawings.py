import docx

doc = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

body = doc._body._element

# 1. Remove Tables 39, 40, 41, 42
for t_idx in [42, 41, 40, 39]: # reverse order so indices in tables don't shift during deletion
    t_elem = doc.tables[t_idx]._tbl
    body.remove(t_elem)
print("Removed Tables 39-42! Remaining tables:", len(doc.tables))

# 2. Find and remove drawing paragraphs (except table 0)
removed_drawings = 0
for p in list(doc.paragraphs):
    if "w:drawing" in p._element.xml:
        # Check if it's inside a table
        is_in_table = p._element.xpath('ancestor::w:tbl')
        if not is_in_table:
            # It is a standalone drawing paragraph in the body!
            body.remove(p._element)
            removed_drawings += 1

print(f"Removed {removed_drawings} standalone drawing paragraphs!")
print("Remaining paragraphs:", len(doc.paragraphs))

# Verify if any drawings remain in paragraphs
drawings_remaining = 0
for p in doc.paragraphs:
    if "w:drawing" in p._element.xml:
        drawings_remaining += 1
print("Drawings remaining in paragraphs:", drawings_remaining)
print("Drawings remaining in tables:", sum(1 for t in doc.tables if "w:drawing" in t._element.xml))
