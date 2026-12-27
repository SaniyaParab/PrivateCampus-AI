
def create_chunks(pages, chunk_size=500, overlap=100):
    chunks = []

    for page in pages:
        words = page["text"].split()

        start = 0

        while start < len(words):
            end = start + chunk_size

            chunk_text = " ".join(words[start:end])

            chunks.append({
                "text": chunk_text,
                "page": page["page"]
            })

            start += chunk_size - overlap

    return chunks


if __name__ == "__main__":
    from document_loader import load_document

    pages = load_document("data/python_syllabus.pdf")

    chunks = create_chunks(pages)

    print("Total chunks:", len(chunks))

    for chunk in chunks[:3]:
        print("\nPage:", chunk["page"])
        print("Text:", chunk["text"][:200])
