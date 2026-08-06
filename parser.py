import fitz     #PyMuPDF

def extract_text_from_pdf(pdf_path):
    """
    Reads a PDF file and returns all extracted text.
    """

    text = ""

    try:
        document = fitz.open(pdf_path)

        for page in document:
            text += page.get_text()

        document.close()

        return text

    except Exception as e:
        print(f"Error reading PDF: {e}")
        return None