with open("scripts/perfect_fyp_report.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if any(var in l for var in ["t1_data =", "abbr_data =", "t5_data =", "t6_data =", "use_cases =", "reqs =", "t37_data =", "t38_data =", "t43_data ="]):
        print(f"Line {i:4d}: {l.strip()[:80]}")
