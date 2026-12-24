import pymupdf
import os


def extract_text(pdf_path):
    document = pymupdf.open(pdf_path)

    all_text = ""

    for page_number, page in enumerate(document, start=1):
        text = page.get_text()

        if not text.strip():
            print(f"Warning: No extractable text on page {page_number}")
            continue

        all_text += f"\n--- Page {page_number} ---\n"
        all_text += text

    document.close()

    return all_text


def save_text(text, output_path):
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(text)


def main():
    pdf_path = input("Enter PDF filename: ")
    output_path = "extracted_text.txt"

    if not os.path.exists(pdf_path):
        print("Error: PDF file not found!")
        return

    try:
        extracted_text = extract_text(pdf_path)

        if not extracted_text.strip():
            print("No extractable text found in this PDF.")
            return

        save_text(extracted_text, output_path)

        print("PDF text extracted successfully!")
        print("Saved to:", output_path)

    except Exception as error:
        print("Something went wrong:", error)


if __name__ == "__main__":
    main()