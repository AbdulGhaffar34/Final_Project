import docx
from pathlib import Path

docx_path = Path("SmartEdu_FYP_Final_Report_Fixed.docx")
if not docx_path.exists():
    docx_path = Path(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

doc = docx.Document(str(docx_path))
print("Sections count:", len(doc.sections))
for i, s in enumerate(doc.sections):
    print(f"Section {i}: top={s.top_margin.inches:.2f} in, bottom={s.bottom_margin.inches:.2f} in, left={s.left_margin.inches:.2f} in, right={s.right_margin.inches:.2f} in, page={s.page_width.inches:.2f}x{s.page_height.inches:.2f} in")

print("\nStyles in document:")
for s in doc.styles:
    if s.type == docx.enum.style.WD_STYLE_TYPE.PARAGRAPH:
        if s.name in ['Normal', 'Heading 1', 'Heading 2', 'Heading 3', 'Heading 4', 'Front Title', 'Divider Title', 'Table Caption', 'Figure Caption', 'Reference']:
            font = s.font
            print(f"- {s.name}: font={font.name}, size={font.size.pt if font.size else 'None'}, bold={font.bold}")
