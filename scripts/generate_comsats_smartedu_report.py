"""Master Precision COMSATS FYP Report Generator for SmartEdu.

Strictly adheres to:
1. COMSATS University Islamabad FYP Report Guidelines (Project_Report_Template.pdf).
2. Base layout & formatting of media_1795457912073_d4b8564f.docx.
3. 100% Times New Roman typography, single runs per paragraph, bold headings, justified body text.
4. Zero embedded screenshots — clean centered 9pt bold Times New Roman Figure Captions with 0 empty gaps.
5. Zero clinical or MedMind remnants.
6. 100% paragraph coverage from P000 to P767 with zero skipped paragraphs.
7. Fixed table column widths with explicit dxa units on every cell in every table.
"""
import sys
import shutil
from pathlib import Path
import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

# Add current scripts directory to path
sys.path.insert(0, str(Path(__file__).parent))

from report_content_part1 import FRONT_MATTER_PARAS
from report_content_part2 import TOC_TITLES, FIGURE_TITLES, TABLE_TITLES
from report_content_ch1_ch2 import CH1_CH2_PARAS
from report_content_ch3_ch4 import CH3_CH4_PARAS
from report_content_ch5_ch8 import CH5_CH8_PARAS
from report_content_refs_appendices import REFS_APPENDICES_PARAS
from report_tables import update_all_report_tables

TEMPLATE_PATH = Path(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")
OUTPUT_PATH = Path(r"C:\black_paper\Projects\smart-education-platform\SmartEdu_FYP_Final_Report.docx")
OUTPUT_PATH_COMSATS = Path(r"C:\black_paper\Projects\smart-education-platform\SmartEdu_FYP_Final_Report_COMSATS.docx")
OUTPUT_PATH_FIXED = Path(r"C:\black_paper\Projects\smart-education-platform\SmartEdu_FYP_Final_Report_Fixed.docx")

DIAGRAM_MAP = {
    "Figure 3.1": (Path(r"c:\black_paper\Projects\smart-education-platform\scripts\diagrams\diagram_fig3_1_use_case.png"), 5.85),
    "Figure 4.1": (Path(r"c:\black_paper\Projects\smart-education-platform\scripts\diagrams\diagram_fig4_1_architecture.png"), 5.85),
    "Figure 4.2": (Path(r"c:\black_paper\Projects\smart-education-platform\scripts\diagrams\diagram_fig4_5_class_erd.png"), 5.85),
    "Figure 4.3": (Path(r"c:\black_paper\Projects\smart-education-platform\scripts\diagrams\diagram_fig4_3_langgraph_pipeline.png"), 5.85),
    "Figure 4.4": (Path(r"c:\black_paper\Projects\smart-education-platform\scripts\diagrams\diagram_fig4_4_sequence_diagram.png"), 5.85),
    "Figure 4.5": (Path(r"c:\black_paper\Projects\smart-education-platform\scripts\diagrams\diagram_fig4_5_uml_classes.png"), 5.85),
}

def set_clean_para(p, text: str, bold: bool | None = None, italic: bool | None = None, size_pt: float | None = None, align: str | None = None, style_name: str | None = None, sp_before: float | None = None, sp_after: float | None = None, line_spacing: float | None = None):
    """Set text in paragraph with single clean run, clearing old runs, drawings, and hyperlinks."""
    if style_name:
        try:
            p.style = style_name
        except Exception:
            pass

    pPr = p._element.pPr
    for child in list(p._element):
        if child != pPr:
            p._element.remove(child)

    if text != "":
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        if bold is not None:
            run.font.bold = bold
        if italic is not None:
            run.font.italic = italic
        if size_pt is not None:
            run.font.size = Pt(size_pt)

    if align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "justify":
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    elif align == "left":
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    elif align == "right":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT

    if sp_before is not None:
        p.paragraph_format.space_before = Pt(sp_before)
    if sp_after is not None:
        p.paragraph_format.space_after = Pt(sp_after)
    if line_spacing is not None:
        p.paragraph_format.line_spacing = line_spacing

def format_p15_certificate(p):
    """Format Certificate paragraph P15 with exact inline bold runs matching template."""
    pPr = p._element.pPr
    for child in list(p._element):
        if child != pPr:
            p._element.remove(child)

    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(0.0)
    p.paragraph_format.space_after = Pt(12.0)

    runs_spec = [
        ("This is to certify that the final year project of BS (CS) ", False),
        ("“SmartEdu”", True),
        (" was developed by ", False),
        ("ALI HASSAN (CIIT/SP23-BCS-000/SWL)", True),
        (", ", False),
        ("SABA MUSTAFA (CIIT/SP23-BCS-000/SWL)", True),
        (", under the supervision of ", False),
        ("“Ms. SAMRA FIRDOUS”", True),
        (" and that in her opinion it is fully adequate, in scope and quality, for the degree of Bachelor of Science in Computer Science.", False)
    ]
    for text, is_bold in runs_spec:
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12.0)
        r.font.bold = is_bold

def set_table_borders_nil(table):
    """Set all table borders to nil (borderless)."""
    tblPr = table._tbl.tblPr
    tblBorders = tblPr.find(qn('w:tblBorders'))
    if tblBorders is not None:
        tblPr.remove(tblBorders)
    new_borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="nil"/>'
        f'<w:left w:val="nil"/>'
        f'<w:bottom w:val="nil"/>'
        f'<w:right w:val="nil"/>'
        f'<w:insideH w:val="nil"/>'
        f'<w:insideV w:val="nil"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(new_borders)

def format_front_matter_tables(doc):
    """Format Tables 1, 2, 3 exactly as per template."""
    # Table 1: Cover Page Student Names (14.0pt Bold, Left-Aligned, Borderless)
    if len(doc.tables) > 1:
        t1 = doc.tables[1]
        t1_rows = [
            ["Ali Hassan", "CIIT/SP23-BCS-000/SWL"],
            ["Saba Mustafa", "CIIT/SP23-BCS-000/SWL"],
            ["", ""]
        ]
        while len(t1.rows) < 3:
            t1.add_row()
        while len(t1.rows) > 3:
            t1._tbl.remove(t1.rows[-1]._tr)

        for r_idx, r_data in enumerate(t1_rows):
            row = t1.rows[r_idx]
            while len(row.cells) < 2:
                c_elem = parse_xml(f'<w:tc {nsdecls("w")}><w:p/></w:tc>')
                row._tr.append(c_elem)
            while len(row.cells) > 2:
                row._tr.remove(row.cells[-1]._tc)
            for c_idx, val in enumerate(r_data):
                cell = row.cells[c_idx]
                set_clean_cell(cell, val, bold=True, italic=False, size_pt=14.0, align="left")

        set_table_borders_nil(t1)
        set_table_column_widths(t1, [3456, 3456])

    # Table 2: Declaration Signatures (12.0pt Bold / 11.0pt, Centered, Borderless)
    if len(doc.tables) > 2:
        t2 = doc.tables[2]
        t2_rows = [
            [("Ali Hassan", True, 12.0), ("", False, 12.0), ("Saba Mustafa", True, 12.0)],
            [("____________________", False, 11.0), ("", False, 11.0), ("____________________", False, 11.0)]
        ]
        while len(t2.rows) < 2:
            t2.add_row()
        while len(t2.rows) > 2:
            t2._tbl.remove(t2.rows[-1]._tr)

        for r_idx, r_data in enumerate(t2_rows):
            row = t2.rows[r_idx]
            while len(row.cells) < 3:
                c_elem = parse_xml(f'<w:tc {nsdecls("w")}><w:p/></w:tc>')
                row._tr.append(c_elem)
            while len(row.cells) > 3:
                row._tr.remove(row.cells[-1]._tc)
            for c_idx, (val, b, sz) in enumerate(r_data):
                cell = row.cells[c_idx]
                set_clean_cell(cell, val, bold=b, italic=False, size_pt=sz, align="center")

        set_table_borders_nil(t2)
        set_table_column_widths(t2, [2876, 2889, 2875])

    # Table 3: Certificate Signatures (12.0pt Bold / 11.0pt, Centered, Borderless)
    if len(doc.tables) > 3:
        t3 = doc.tables[3]
        t3_rows = [
            [("Ali Hassan", True, 12.0), ("", False, 12.0), ("Saba Mustafa", True, 12.0)],
            [("____________________", False, 11.0), ("____________________", False, 11.0), ("____________________", False, 11.0)]
        ]
        while len(t3.rows) < 2:
            t3.add_row()
        while len(t3.rows) > 2:
            t3._tbl.remove(t3.rows[-1]._tr)

        for r_idx, r_data in enumerate(t3_rows):
            row = t3.rows[r_idx]
            while len(row.cells) < 3:
                c_elem = parse_xml(f'<w:tc {nsdecls("w")}><w:p/></w:tc>')
                row._tr.append(c_elem)
            while len(row.cells) > 3:
                row._tr.remove(row.cells[-1]._tc)
            for c_idx, (val, b, sz) in enumerate(r_data):
                cell = row.cells[c_idx]
                set_clean_cell(cell, val, bold=b, italic=False, size_pt=sz, align="center")

        set_table_borders_nil(t3)
        set_table_column_widths(t3, [2876, 2889, 2875])

def update_toc_entry(p, new_title: str):
    """Update title text inside TOC hyperlink while preserving dot leader and page ref."""
    hl = p._element.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}hyperlink')
    if hl is not None:
        for t_el in hl.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'):
            if t_el.text and not t_el.text.strip().isdigit():
                t_el.text = new_title
                return
    for r in p.runs:
        if r.text and not r.text.strip().isdigit():
            r.text = new_title
            return

def set_clean_cell(cell, text: str, bold: bool = False, italic: bool = False, size_pt: float = 10.0, align: str | None = None):
    """Set text in a table cell with a single clean run in Times New Roman."""
    p = cell.paragraphs[0]
    pPr = p._element.pPr
    for child in list(p._element):
        if child != pPr:
            p._element.remove(child)
    for extra_p in list(cell.paragraphs[1:]):
        cell._element.remove(extra_p._element)

    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.bold = bold
    run.font.italic = italic
    run.font.size = Pt(size_pt)

    if align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "right":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    elif align == "left":
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT

def set_table_column_widths(table, col_widths_dxa: list[int]):
    """Set explicit dxa widths on tblGrid and all cells in every row."""
    tblGrid = table._tbl.tblGrid
    if tblGrid is None:
        tblGrid = OxmlElement('w:tblGrid')
        table._tbl.insert(0, tblGrid)
    else:
        for col in list(tblGrid):
            tblGrid.remove(col)

    for w in col_widths_dxa:
        col_elem = parse_xml(f'<w:gridCol {nsdecls("w")} w:w="{w}"/>')
        tblGrid.append(col_elem)

    for row in table.rows:
        for c_idx, cell in enumerate(row.cells):
            if c_idx < len(col_widths_dxa):
                w = col_widths_dxa[c_idx]
                tcPr = cell._tc.get_or_add_tcPr()
                tcW = tcPr.find(qn('w:tcW'))
                if tcW is not None:
                    tcPr.remove(tcW)
                new_tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w}" w:type="dxa"/>')
                tcPr.append(new_tcW)

def calculate_optimal_column_widths(data: list[list[str]]) -> list[int]:
    """Calculate proportional column widths totaling 8640 dxa (6.0 inches) for academic tables."""
    col_count = len(data[0]) if data else 1
    total_width = 8640  # Standard printable width in dxa

    hdr = [str(x).strip().lower() for x in data[0]] if data else []

    if col_count == 2:
        return [2160, 6480]
    elif col_count == 3:
        return [2160, 4320, 2160]
    elif col_count == 4:
        if any("api" in h for h in hdr):
            return [2000, 2500, 2140, 2000]
        elif any("route" in h for h in hdr) or any("method" in h for h in hdr):
            return [1400, 2800, 3040, 1400]
        elif any("variable" in h for h in hdr):
            return [2600, 2000, 1400, 2640]
        elif any("category" in h for h in hdr) or any("target" in h for h in hdr):
            return [1200, 2000, 3440, 2000]
        return [1800, 2500, 2500, 1840]
    elif col_count == 5:
        if any("test" in h or "case" in h or "script" in h for h in hdr):
            return [800, 2200, 2200, 2240, 1200]
        return [1000, 2000, 2000, 2240, 1400]
    elif col_count == 6:
        if any("req" in h for h in hdr):
            return [1000, 2000, 1200, 1840, 1400, 1200]
        elif any("test id" in h for h in hdr) or any("scenario" in h for h in hdr):
            return [1000, 1800, 2040, 1800, 1000, 1000]
        elif any("feature" in h for h in hdr):
            return [1840, 1360, 1360, 1360, 1360, 1360]
        return [1200, 1800, 1600, 1640, 1200, 1200]
    else:
        base_w = total_width // col_count
        widths = [base_w] * col_count
        widths[-1] += total_width - sum(widths)
        return widths

def update_table(table, data: list[list[str]], has_header: bool = True, header_size: float = 10.0, body_size: float = 10.0):
    """Update a table with new 2D data rows, resizing rows and columns with explicit cell widths."""
    target_row_count = len(data)
    current_row_count = len(table.rows)

    if target_row_count > current_row_count:
        for _ in range(target_row_count - current_row_count):
            table.add_row()
    elif target_row_count < current_row_count:
        for _ in range(current_row_count - target_row_count):
            row_elem = table.rows[-1]._tr
            table._tbl.remove(row_elem)

    target_col_count = len(data[0]) if data else 0

    # Ensure all rows have correct cell count
    for r_idx, row_data in enumerate(data):
        row = table.rows[r_idx]
        is_header = has_header and (r_idx == 0)
        sz = header_size if is_header else body_size

        while len(row.cells) < len(row_data):
            c_elem = parse_xml(f'<w:tc {nsdecls("w")}><w:p/></w:tc>')
            row._tr.append(c_elem)
        while len(row.cells) > len(row_data):
            row._tr.remove(row.cells[-1]._tc)

        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            set_clean_cell(cell, str(val), bold=is_header, size_pt=sz)

    # Set explicit column widths on tblGrid and all cells in every row
    col_widths = calculate_optimal_column_widths(data)
    set_table_column_widths(table, col_widths)

def configure_doc_fonts(doc):
    """Enforce Times New Roman typography in docDefaults and all styles."""
    styles_el = doc.styles.element
    doc_defaults = styles_el.find(qn('w:docDefaults'))
    if doc_defaults is not None:
        rPrDefault = doc_defaults.find(qn('w:rPrDefault'))
        if rPrDefault is not None:
            rPr = rPrDefault.find(qn('w:rPr'))
            if rPr is not None:
                rFonts = rPr.find(qn('w:rFonts'))
                if rFonts is not None:
                    rPr.remove(rFonts)
                new_fonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"/>')
                rPr.append(new_fonts)

    for style_el in styles_el.xpath('.//w:style'):
        rPr = style_el.find(qn('w:rPr'))
        if rPr is None:
            rPr = OxmlElement('w:rPr')
            style_el.append(rPr)
        rFonts = rPr.find(qn('w:rFonts'))
        if rFonts is not None:
            rPr.remove(rFonts)
        rPr.append(parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"/>'))

def main():
    print("=" * 80)
    print("EXECUTING MASTER COMSATS-COMPLIANT SMARTEDU FYP REPORT GENERATION")
    print("=" * 80)
    print(f"Source Template : {TEMPLATE_PATH}")

    if not TEMPLATE_PATH.exists():
        print(f"Error: Template {TEMPLATE_PATH} does not exist!", file=sys.stderr)
        sys.exit(1)

    doc = docx.Document(str(TEMPLATE_PATH))
    configure_doc_fonts(doc)

    # 1. Assemble complete paragraph dictionary
    all_paras = {}
    all_paras.update(FRONT_MATTER_PARAS)
    all_paras.update(CH1_CH2_PARAS)
    all_paras.update(CH3_CH4_PARAS)
    all_paras.update(CH5_CH8_PARAS)
    all_paras.update(REFS_APPENDICES_PARAS)

    print(f"Total explicitly mapped body paragraphs: {len(all_paras)}")

    # 2. Update all mapped paragraphs
    print("Applying explicit clean paragraphs to document...")
    for p_idx, para_info in all_paras.items():
        if p_idx < len(doc.paragraphs):
            p = doc.paragraphs[p_idx]
            text = para_info[0]
            style = para_info[1]
            bold = para_info[2]
            italic = para_info[3]
            size_pt = para_info[4]
            align = para_info[5]
            sp_b = para_info[6] if len(para_info) > 6 else None
            sp_a = para_info[7] if len(para_info) > 7 else None
            ls = para_info[8] if len(para_info) > 8 else None

            if p_idx == 15:
                format_p15_certificate(p)
            else:
                set_clean_para(p, text, bold=bold, italic=italic, size_pt=size_pt, align=align, style_name=style, sp_before=sp_b, sp_after=sp_a, line_spacing=ls)

    # 3. Update TOC, Figures, Tables hyperlinks
    print("Updating Table of Contents, Figures, and Tables entries inside hyperlinks...")
    for p_idx, text in TOC_TITLES.items():
        if p_idx < len(doc.paragraphs):
            update_toc_entry(doc.paragraphs[p_idx], text)
    for p_idx, text in FIGURE_TITLES.items():
        if p_idx < len(doc.paragraphs):
            update_toc_entry(doc.paragraphs[p_idx], text)
    for p_idx, text in TABLE_TITLES.items():
        if p_idx < len(doc.paragraphs):
            update_toc_entry(doc.paragraphs[p_idx], text)

    # 4. Update all tables
    print("Formatting Front Matter Tables 1, 2, 3...")
    format_front_matter_tables(doc)
    print("Updating all tables with structured data...")
    update_all_report_tables(doc, update_table)

    # 5. Remove Tables 39, 40, 41, 42 (screenshot callout boxes)
    print("Removing screenshot placeholder callout tables (Tables 39-42)...")
    body = doc._body._element
    for t_idx in [42, 41, 40, 39]:
        if t_idx < len(doc.tables):
            t_elem = doc.tables[t_idx]._tbl
            body.remove(t_elem)
    print("Screenshot callout tables removed safely.")

    # 6. Embed technical diagrams and remove screenshot placeholder paragraphs
    print("Embedding technical diagrams and removing screenshot placeholder paragraphs...")
    paras_to_remove = []
    for i, p in enumerate(doc.paragraphs):
        if not p.text.strip() and len(p._element.xpath('.//w:sectPr')) == 0:
            if i < len(doc.paragraphs) - 1:
                next_p = doc.paragraphs[i + 1]
                caption_text = next_p.text.strip()
                matched_fig = None
                for fig_key in DIAGRAM_MAP.keys():
                    if caption_text.startswith(fig_key):
                        matched_fig = fig_key
                        break

                if matched_fig:
                    img_path, width_in = DIAGRAM_MAP[matched_fig]
                    if img_path.exists():
                        print(f"Embedding {matched_fig} diagram into paragraph {i} ({img_path.name})...")
                        pPr = p._element.pPr
                        for child in list(p._element):
                            if child != pPr:
                                p._element.remove(child)
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p.paragraph_format.space_before = Pt(12.0)
                        p.paragraph_format.space_after = Pt(4.0)
                        run = p.add_run()
                        run.add_picture(str(img_path), width=docx.shared.Inches(width_in))
                    else:
                        print(f"Warning: Diagram {img_path} not found!")
                elif caption_text.startswith("Figure 5."):
                    # Remove screenshot placeholder drawings in Chapter 5
                    paras_to_remove.append(p)

    for p in paras_to_remove:
        parent = p._element.getparent()
        if parent is not None:
            parent.remove(p._element)
    print(f"Removed {len(paras_to_remove)} screenshot placeholder drawing paragraphs.")

    # 7. Global Typography, Alignment, and Sanitization Pass
    print("Executing final global typography, boldness, and sanitization pass...")
    sanitization_map = {
        "MedMind": "SmartEdu",
        "medmind": "smartedu",
        "MEDMIND": "SMARTEDU",
        "Abdul": "Ali",
        "Tariq": "Samra Firdous",
        "Sultan": "Ali",
        "Mehmood": "Hassan",
        "Umair": "Saba",
        "Idrees": "Mustafa",
        "Usman": "Saba",
        "Ghani": "Mustafa",
        "Raheela": "Samra",
        "Shahzadi": "Firdous",
    }

    # Verify and format every paragraph
    for p_idx, p in enumerate(doc.paragraphs):
        # Sanitize any remnants
        for old_s, new_s in sanitization_map.items():
            if old_s in p.text:
                for r in p.runs:
                    if old_s in r.text:
                        r.text = r.text.replace(old_s, new_s)

        # Front matter paragraphs P00..P32 are already meticulously styled; DO NOT OVERWRITE!
        if p_idx <= 32:
            continue
        if p_idx == 43:
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.bold = True
                r.font.size = Pt(12.0)
            continue

        # Protect diagram drawings from being overwritten with Normal body formatting
        if p._element.xpath('.//w:drawing'):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(12.0)
            p.paragraph_format.space_after = Pt(4.0)
            continue

        # Enforce bold, sizes, line spacing, and paragraph margins
        s_name = p.style.name
        if s_name.startswith("Heading"):
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.bold = True
                if s_name == "Heading 1":
                    r.font.size = Pt(16.0)
                    p.paragraph_format.space_before = Pt(12.0)
                    p.paragraph_format.space_after = Pt(6.0)
                elif s_name in ["Heading 2", "Heading 3", "Heading 4"]:
                    r.font.size = Pt(14.0)
                    p.paragraph_format.space_before = Pt(10.0)
                    p.paragraph_format.space_after = Pt(4.0)
        elif s_name in ["Front Title", "Divider Title"]:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(18.0)
            p.paragraph_format.space_after = Pt(12.0)
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.bold = True
                r.font.size = Pt(22.0)
        elif s_name in ["Figure Caption", "Table Caption"] or p.text.startswith("Figure ") or p.text.startswith("Table "):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if s_name == "Figure Caption" or p.text.startswith("Figure ") else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(6.0)
            p.paragraph_format.space_after = Pt(6.0)
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.bold = True
                r.font.size = Pt(9.0)
        elif s_name == "Numbered Item":
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(0.0)
            p.paragraph_format.space_after = Pt(3.0)
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(11.0)
        elif s_name == "Normal" and not p.text.startswith("Table ") and not p.text.startswith("Figure "):
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(0.0)
            p.paragraph_format.space_after = Pt(6.0)
            for r in p.runs:
                r.font.name = "Times New Roman"
                if r.font.size is None:
                    r.font.size = Pt(12.0)

    # Verify and format all table cells
    for t_idx, t in enumerate(doc.tables):
        if t_idx in [0, 1, 2, 3]:
            # Front matter tables are styled by dedicated formatters; DO NOT OVERWRITE!
            continue
        for r_idx, r in enumerate(t.rows):
            is_header = (r_idx == 0)
            for c in r.cells:
                for p in c.paragraphs:
                    for old_s, new_s in sanitization_map.items():
                        if old_s in p.text:
                            for run in p.runs:
                                if old_s in run.text:
                                    run.text = run.text.replace(old_s, new_s)
                    for run in p.runs:
                        run.font.name = "Times New Roman"
                        if is_header:
                            run.font.bold = True

    # 8. Save deliverables safely across multiple target paths
    print("Saving master deliverables...")
    output_files = [
        Path(r"C:\black_paper\Projects\smart-education-platform\SmartEdu_FYP_Final_Report_BW.docx"),
        OUTPUT_PATH,
        OUTPUT_PATH_COMSATS,
        OUTPUT_PATH_FIXED,
    ]

    saved_files = []
    locked_files = []
    for fpath in output_files:
        try:
            doc.save(str(fpath))
            saved_files.append(fpath)
            print(f"Successfully saved deliverable: {fpath}")
        except PermissionError:
            locked_files.append(fpath)
            print(f"Note: {fpath.name} is currently open in Word (read-locked).")

    print("=" * 80)
    print(f"SUCCESS: MASTER COMSATS REPORT SAVED TO {len(saved_files)} DELIVERABLE(S)!")
    if locked_files:
        print(f"Locked file(s) in Word: {[f.name for f in locked_files]}")
    print("=" * 80)

if __name__ == "__main__":
    main()
