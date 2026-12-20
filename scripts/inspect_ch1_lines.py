with open("scripts/perfect_fyp_report.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(484, 682):
    if "doc.paragraphs[" in lines[i]:
        print(f"{i:4d}: {lines[i].strip()}")
