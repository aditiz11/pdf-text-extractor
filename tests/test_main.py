
import pymupdf
from main import extract_text, save_text


def test_extract_text_from_pdf(tmp_path):
    pdf_path = tmp_path / "sample.pdf"

    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((72, 72), "This is sample PDF text.")
    document.save(pdf_path)
    document.close()

    text = extract_text(str(pdf_path))

    assert "This is sample PDF text." in text


def test_extract_text_from_scanned_pdf(tmp_path):
    pdf_path = tmp_path / "scanned.pdf"

    document = pymupdf.open()
    document.new_page()
    document.save(pdf_path)
    document.close()

    text = extract_text(str(pdf_path))

    assert text == ""


def test_save_text(tmp_path):
    content = "This is sample extracted PDF text."

    output_file = tmp_path / "output.txt"

    save_text(content, output_file)

    saved_content = output_file.read_text(encoding="utf-8")

    assert saved_content == content
