import re

with open("scripts/perfect_fyp_report.py", "r", encoding="utf-8") as f:
    code = f.read()

# Extract sections
# 1. t1_data, t2_data, t3_data
m1 = re.search(r'(t1_data = \[.*?update_table\(doc\.tables\[3\], t3_data.*?\))', code, re.DOTALL)

# 2. abbr_data
m2 = re.search(r'(abbr_data = \[.*?update_table\(doc\.tables\[4\], abbr_data.*?\))', code, re.DOTALL)

# 3. t5_data
m3 = re.search(r'(t5_data = \[.*?update_table\(doc\.tables\[5\], t5_data.*?\))', code, re.DOTALL)

# 4. t6_data
m4 = re.search(r'(t6_data = \[.*?update_table\(doc\.tables\[6\], t6_data.*?\))', code, re.DOTALL)

# 5. use_cases
m5 = re.search(r'(use_cases = \[.*?update_table\(t_obj, fields.*?\))', code, re.DOTALL)

# 6. func_reqs
m6 = re.search(r'(func_reqs = \[.*?update_table\(t_obj, fields.*?\))', code, re.DOTALL)

# 7. t37_data
m7 = re.search(r'(t37_data = \[.*?update_table\(doc\.tables\[37\], t37_data.*?\))', code, re.DOTALL)

# 8. t43 to t51
m8 = re.search(r'(t43_data = \[.*?update_table\(doc\.tables\[51\], t51_data.*?\))', code, re.DOTALL)

print("Matches found:")
for i, m in enumerate([m1, m2, m3, m4, m5, m6, m7, m8]):
    print(f"Match {i+1}: {'Found' if m else 'NOT FOUND'}")
