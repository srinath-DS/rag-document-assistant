import fitz

def extract_text_with_pages(pdf_path: str):
    """
    Extract text from a PDF page by page.
    """

    pages = []

    with fitz.open(pdf_path) as document:

        for page_number, page in enumerate(document, start=1):

            text = page.get_text().strip()

            if text:

                pages.append({
                    "page": page_number,
                    "text": text
                })

    return pages