# PDF Text Extractor

A Python application that extracts text from text-based PDF documents and saves the extracted content to a `.txt` file.

## Features

- Extracts text from PDF documents using PyMuPDF.
- Processes PDFs page by page.
- Adds page markers to the extracted text.
- Detects pages with no extractable text.
- Saves extracted content to a text file.
- Handles missing PDF files and extraction errors.
- Includes automated tests using pytest.

## Tech Stack

- Python 3.13
- PyMuPDF
- pytest

## Project Structure

```text
pdf-text-extractor/
├── tests/
│   └── test_main.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

Clone the repository:

```bash
git clone <your-repository-url>
cd pdf-text-extractor
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

Enter the PDF filename when prompted.

Example:

```text
Enter PDF filename: sample.pdf

PDF text extracted successfully!
Saved to: extracted_text.txt
```

The extracted content is saved in `extracted_text.txt`, with page markers to distinguish the text from each page.

## Running Tests

Execute the automated test suite:

```bash
python -m pytest -v
```

The tests cover:
- Text extraction from a PDF.
- Handling PDFs without extractable text.
- Saving extracted text to a file.

## Screenshots

### PDF Text Extraction
![PDF Extraction](screenshots/pdf-extraction-success.png)

### Extracted Text Output
![Extracted Text](screenshots/extracted-text-output.png)

### Automated Tests
![Pytest Results](screenshots/pytest-results.png)

## Limitations

- Designed for text-based PDFs.
- Scanned PDFs and image-only documents do not produce extractable text.
- OCR support is not currently implemented.

## Future Improvements

- Add OCR support for scanned PDFs.
- Support custom output file paths.
- Add a graphical or web-based interface.

## License

This project is open source and available under the MIT License.