with open("scripts/perfect_fyp_report.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(1346, 1375):
    print(f"{i:4d}: {lines[i]}", end="")
