import pdfplumber


def extract_pdf(file):
    """
    Extract raw content from a PDF file.

    Returns:
        dict: {
            "pages": [
                {
                    "page": 1,
                    "text": "...",
                    "tables": [...]
                }
            ]
        }
    """

    result = {"pages": []}

    with pdfplumber.open(file) as pdf:
        for i, page in enumerate(pdf.pages):
            page_data = {
                "page": i + 1,
                "text": page.extract_text(),
                "tables": page.extract_tables()
            }

            result["pages"].append(page_data)

    return result