import zipfile
import xml.etree.ElementTree as ET

docx_path = r"C:\Users\Dell\.gemini\antigravity\brain\9a24f82b-c4a7-4da4-bba3-22bab4a69d6f\.user_uploaded\media_1795457912073_d4b8564f.docx"

with zipfile.ZipFile(docx_path, 'r') as z:
    if 'word/theme/theme1.xml' in z.namelist():
        theme_xml = z.read('word/theme/theme1.xml')
        root = ET.fromstring(theme_xml)
        for el in root.iter():
            if el.tag.endswith('fontScheme'):
                major = el.find('{http://schemas.openxmlformats.org/drawingml/2006/main}majorFont')
                minor = el.find('{http://schemas.openxmlformats.org/drawingml/2006/main}minorFont')
                if major is not None:
                    latin = major.find('{http://schemas.openxmlformats.org/drawingml/2006/main}latin')
                    print("Major Latin font:", latin.attrib if latin is not None else None)
                if minor is not None:
                    latin = minor.find('{http://schemas.openxmlformats.org/drawingml/2006/main}latin')
                    print("Minor Latin font:", latin.attrib if latin is not None else None)
