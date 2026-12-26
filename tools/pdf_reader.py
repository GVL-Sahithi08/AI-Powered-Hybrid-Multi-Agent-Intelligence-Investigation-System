
import pymupdf
from pathlib import Path


def extract_pdf_text(pdf_path: str):

    """
    Extract text from a PDF page by page.
    Preserve the original filename and page numbers.
    """

    path = Path(pdf_path)

    # Check whether the PDF exists
    if not path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {pdf_path}"
        )

    # Check file extension
    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    document = pymupdf.open(str(path))

    pages = []
    total_pages = document.page_count

    try:

        for page_number, page in enumerate(document, start=1):

            page_text = page.get_text("text").strip()

            if page_text:

                pages.append({
                    "filename": path.name,
                    "page_number": page_number,
                    "text": page_text
                })

    finally:
        document.close()

    return {
        "filename": path.name,
        "total_pages": total_pages,
        "extracted_pages": len(pages),
        "pages": pages
    }


# Test the PDF reader independently
if __name__ == "__main__":

    print("\n===== INTELLSCOPE PDF READER =====\n")

    pdf_path = input("Enter the PDF file path: ")

    try:

        result = extract_pdf_text(pdf_path)

        print("\nPDF EXTRACTION SUCCESSFUL!")

        print("Filename:", result["filename"])
        print("Total pages:", result["total_pages"])
        print("Pages with extracted text:", result["extracted_pages"])

        for page in result["pages"]:

            print(f"\n--- PAGE {page['page_number']} ---")
            print(page["text"][:1000])

    except Exception as error:

        print("\nPDF EXTRACTION FAILED!")
        print("Error:", error)
