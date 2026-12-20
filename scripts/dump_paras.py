import docx
import json

doc = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")

data = []
for i, p in enumerate(doc.paragraphs):
    data.append({
        "index": i,
        "style": p.style.name,
        "text": p.text
    })

with open("paragraphs_dump.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Dumped {len(data)} paragraphs.")
