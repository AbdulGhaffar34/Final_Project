import docx
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
from docx.shared import Pt

def test_transform():
    doc = docx.Document(r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx")
    
    # 1. Update docDefaults to Arial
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
                new_fonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="Arial" w:cs="Arial"/>')
                rPr.append(new_fonts)
    
    # 2. Update styles in styles.xml
    for s_name in ['Normal', 'Heading1', 'Heading2', 'Heading3', 'Heading4', 'FrontTitle', 'DividerTitle', 'TableCaption', 'FigureCaption', 'Reference', 'NumberedItem', 'CellText']:
        style_el = styles_el.find(f".//w:style[@w:styleId='{s_name}']", {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'})
        if style_el is not None:
            rPr = style_el.find(qn('w:rPr'))
            if rPr is None:
                rPr = OxmlElement('w:rPr')
                style_el.append(rPr)
            rFonts = rPr.find(qn('w:rFonts'))
            if rFonts is not None:
                rPr.remove(rFonts)
            rPr.append(parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="Arial" w:cs="Arial"/>'))
            
    print("Successfully updated styles to Arial!")

test_transform()
