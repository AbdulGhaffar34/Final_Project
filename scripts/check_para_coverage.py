import sys
from pathlib import Path

# Add scripts directory to path
sys.path.insert(0, str(Path(__file__).parent))

from report_content_part1 import FRONT_MATTER_PARAS
from report_content_part2 import TOC_TITLES, FIGURE_TITLES, TABLE_TITLES
from report_content_ch1_ch2 import CH1_CH2_PARAS
from report_content_ch3_ch4 import CH3_CH4_PARAS
from report_content_ch5_ch8 import CH5_CH8_PARAS
from report_content_refs_appendices import REFS_APPENDICES_PARAS

all_paras = {}
all_paras.update(FRONT_MATTER_PARAS)
all_paras.update(CH1_CH2_PARAS)
all_paras.update(CH3_CH4_PARAS)
all_paras.update(CH5_CH8_PARAS)
all_paras.update(REFS_APPENDICES_PARAS)

print("Direct paras defined:", len(all_paras))
print("TOC titles defined:", len(TOC_TITLES))
print("Figure titles defined:", len(FIGURE_TITLES))
print("Table titles defined:", len(TABLE_TITLES))

missing_body = []
for i in range(768):
    if 46 <= i <= 204:
        # In TOC/Lists range
        continue
    if i not in all_paras:
        missing_body.append(i)

print(f"Missing body paragraphs count: {len(missing_body)}")
if missing_body:
    print("Missing body indices:", missing_body)
else:
    print("ALL 609 BODY PARAGRAPHS FROM 0 TO 767 ARE 100% COVERED!")
