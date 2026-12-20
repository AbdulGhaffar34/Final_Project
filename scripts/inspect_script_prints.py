import re

with open("scripts/perfect_fyp_report.py", "r", encoding="utf-8") as f:
    text = f.read()

prints = re.findall(r'print\("([^"]+)"\)', text)
for p in prints:
    print("-", p)
