import fitz     #PyMuPDF

def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract all text from a PDF.

    Parameters
    ----------
    pdf_path : str
        Path to PDF.

    Returns
    -------
    str
        Extracted text.
    """

    text = ""

    try:
        document = fitz.open(pdf_path)

        for page in document:
            text += page.get_text()

        document.close()

        return text

    except Exception as e:

        print(f"Error reading {pdf_path}")

        print(e)

        return ""