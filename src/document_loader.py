
import pymupdf
import os

PDF_PATH = "data/python_syllabus.pdf"


def load_document(pdf_path):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(
            f"PDF not found: {pdf_path}"
        )

    document = pymupdf.open(pdf_path)

    pages = []

    for page_number, page in enumerate(document, start=1):
        text = page.get_text("text").strip()

        if text:
            pages.append({
                "page": page_number,
                "text": text
            })

    document.close()

    return pages


if __name__ == "__main__":
    pages = load_document(PDF_PATH)

    print("Total pages with extracted text:", len(pages))

    for page in pages[:3]:
        print("\nPage:", page["page"])
        print(page["text"][:500])
