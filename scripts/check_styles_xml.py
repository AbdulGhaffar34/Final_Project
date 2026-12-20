import docx
import zipfile
import xml.etree.ElementTree as ET

docx_path = r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx"

with zipfile.ZipFile(docx_path, 'r') as z:
    # 1. fontTable.xml
    if 'word/fontTable.xml' in z.namelist():
        font_xml = z.read('word/fontTable.xml')
        root = ET.fromstring(font_xml)
        fonts = [el.attrib.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}name') for el in root]
        print("Fonts in fontTable.xml:", fonts)

    # 2. settings.xml
    if 'word/settings.xml' in z.namelist():
        settings_xml = z.read('word/settings.xml')
        print("Has settings.xml:", len(settings_xml))

    # 3. styles.xml: check docDefaults
    styles_xml = z.read('word/styles.xml')
    s_root = ET.fromstring(styles_xml)
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    doc_defaults = s_root.find('w:docDefaults', ns)
    if doc_defaults is not None:
        rPrDefault = doc_defaults.find('w:rPrDefault', ns)
        if rPrDefault is not None:
            rPr = rPrDefault.find('w:rPr', ns)
            if rPr is not None:
                rFonts = rPr.find('w:rFonts', ns)
                if rFonts is not None:
                    print("Default rFonts:", rFonts.attrib)
                sz = rPr.find('w:sz', ns)
                if sz is not None:
                    print("Default sz:", sz.attrib)
                color = rPr.find('w:color', ns)
                if color is not None:
                    print("Default color:", color.attrib)
        pPrDefault = doc_defaults.find('w:pPrDefault', ns)
        if pPrDefault is not None:
            pPr = pPrDefault.find('w:pPr', ns)
            if pPr is not None:
                spacing = pPr.find('w:spacing', ns)
                if spacing is not None:
                    print("Default spacing:", spacing.attrib)

    # Check key styles in styles.xml
    print("\n--- Key styles in styles.xml ---")
    for style in s_root.findall('w:style', ns):
        s_id = style.attrib.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}styleId')
        s_name = style.find('w:name', ns)
        name_val = s_name.attrib.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val') if s_name is not None else s_id
        rPr = style.find('w:rPr', ns)
        rFonts = rPr.find('w:rFonts', ns) if rPr is not None else None
        sz = rPr.find('w:sz', ns) if rPr is not None else None
        b = rPr.find('w:b', ns) if rPr is not None else None
        color = rPr.find('w:color', ns) if rPr is not None else None
        pPr = style.find('w:pPr', ns)
        jc = pPr.find('w:jc', ns) if pPr is not None else None
        spacing = pPr.find('w:spacing', ns) if pPr is not None else None
        
        if s_id in ['Normal', 'Heading1', 'Heading2', 'Heading3', 'Heading4', 'DividerTitle', 'FrontTitle', 'TableCaption', 'FigureCaption', 'Figure', 'Reference', 'NumberedItem']:
            font_str = rFonts.attrib.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}ascii') if rFonts is not None else "inherited"
            sz_str = sz.attrib.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val') if sz is not None else "inherited"
            jc_str = jc.attrib.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val') if jc is not None else "inherited"
            print(f"Style: {s_id:15s} (Name: {name_val:15s}) | Font: {font_str} | Sz: {sz_str} | Jc: {jc_str} | Bold: {b is not None}")
