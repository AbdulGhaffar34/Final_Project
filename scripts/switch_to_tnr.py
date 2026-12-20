with open("scripts/generate_comsats_smartedu_report.py", "r", encoding="utf-8") as f:
    text = f.read()

# Replace all Arial with Times New Roman
text = text.replace('"Arial"', '"Times New Roman"')
text = text.replace("'Arial'", "'Times New Roman'")
text = text.replace('w:ascii="Arial"', 'w:ascii="Times New Roman"')
text = text.replace('w:hAnsi="Arial"', 'w:hAnsi="Times New Roman"')
text = text.replace('w:eastAsia="Arial"', 'w:eastAsia="Times New Roman"')
text = text.replace('w:cs="Arial"', 'w:cs="Times New Roman"')
text = text.replace("Arial typography", "Times New Roman typography")
text = text.replace("Arial Figure Captions", "Times New Roman Figure Captions")
text = text.replace("100% Arial", "100% Times New Roman")

with open("scripts/generate_comsats_smartedu_report.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Updated scripts/generate_comsats_smartedu_report.py to 100% Times New Roman!")
