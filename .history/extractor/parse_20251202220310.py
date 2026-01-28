import re
from PyPDF2 import PdfReader

def extract_form16_data(filepath):
    reader = PdfReader(filepath)
    full_text = ""

    for page in reader.pages:
        txt = page.extract_text()
        if txt:
            full_text += txt + "\n"
    print("Extracted Text:", full_text)  # Debugging line to see extracted text
