from app.services.pdf_service import extract_text_from_pdf

def test_pdf_text_extraction():
    pdf_path = "uploads/0a72fb89f8414ca889796220ade85943.pdf"

    extracted_text = extract_text_from_pdf(pdf_path)

    assert isinstance(extracted_text, str)
    assert len(extracted_text) > 0

    print("PDF Text Extraction Successful!")
    print("Total Characters:", len(extracted_text))