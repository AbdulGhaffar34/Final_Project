import json

with open("paragraphs_dump.json", "r", encoding="utf-8") as f:
    paras = json.load(f)

ranges = [
    ("Chapter 1: Introduction", 205, 269),
    ("Chapter 2: Problem Definition", 270, 317),
    ("Chapter 3: Requirement Analysis", 318, 418),
    ("Chapter 4: Design and Architecture", 419, 488),
    ("Chapter 5: Implementation", 489, 662),
    ("Chapter 6: Testing and Evaluation", 663, 700),
    ("Chapter 7: Conclusion and Future Work", 701, 722),
    ("Chapter 8: References", 723, 759),
    ("Appendices", 760, 767)
]

for title, start, end in ranges:
    print(f"=== {title} (P{start} to P{end}) ===")
    for p in paras[start:end+1]:
        if p["style"].startswith("Heading") or p["style"] in ["Front Title", "Divider Title"] or p["text"].startswith("Table ") or p["text"].startswith("Figure ") or p["style"] in ["Table Caption", "Figure Caption"]:
            print(f"  P{p['index']:03d} [{p['style']}]: {p['text']}")
