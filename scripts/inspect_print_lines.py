with open("scripts/perfect_fyp_report.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if l.strip().startswith('print("Updating') or l.strip().startswith('print("Removing') or l.strip().startswith('print("Executing'):
        print(f"Line {i:4d}: {l.strip()}")
