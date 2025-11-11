import fitz  # PyMuPDF

def extract_text_from_pdf(file_storage):
    """
    Extract text from a PDF file provided as Flask FileStorage.
    Returns a string with full text of the PDF.
    """
    pdf_bytes = file_storage.read()
    text = ""
    try:
        with fitz.open(stream=pdf_bytes, filetype="pdf") as doc:
            for page in doc:
                text += page.get_text()
    except Exception as e:
        raise RuntimeError(f"Failed to extract PDF text: {str(e)}")
    return text
