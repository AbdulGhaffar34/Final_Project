import docx

doc = docx.Document("SmartEdu_FYP_Final_Report_Fixed.docx")
p = doc.paragraphs[142] # List of Figures first entry
print("P[142] XML:")
print(p._element.xml)
