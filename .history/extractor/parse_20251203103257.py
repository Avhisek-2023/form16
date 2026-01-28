import pdfplumber
def extract_form16_data(filepath):
    reader = PdfReader(filepath)
    full_text = ""

    for page in reader.pages:
        txt = page.extract_text()
        if txt:
            full_text += txt + "\n"
    return full_text
