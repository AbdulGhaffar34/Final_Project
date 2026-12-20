import docx

doc = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")
p_count_before = len(doc.paragraphs)
t_count_before = len(doc.tables)
print(f"Before: {p_count_before} paragraphs, {t_count_before} tables")

# Find and remove table 39
tbl_elem = doc.tables[39]._tbl
doc._body._element.remove(tbl_elem)

p_count_after = len(doc.paragraphs)
t_count_after = len(doc.tables)
print(f"After: {p_count_after} paragraphs, {t_count_after} tables")
assert p_count_before == p_count_after, "Paragraph count changed!"
print("CONFIRMED: Removing a table does NOT change paragraph count or indices!")
