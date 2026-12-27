
import ollama
import numpy as np


def generate_embedding(text):
    response = ollama.embed(
        model="nomic-embed-text",
        input=text
    )

    return np.array(
        response["embeddings"][0],
        dtype=np.float32
    )


def embed_chunks(chunks):
    embedded_chunks = []

    for chunk in chunks:
        vector = generate_embedding(chunk["text"])

        embedded_chunks.append({
            "text": chunk["text"],
            "page": chunk["page"],
            "embedding": vector
        })

    return embedded_chunks


if __name__ == "__main__":
    from document_loader import load_document
    from chunker import create_chunks

    pages = load_document("data/python_syllabus.pdf")
    chunks = create_chunks(pages)

    results = embed_chunks(chunks)

    print("Total embedded chunks:", len(results))
    print("Embedding dimensions:", len(results[0]["embedding"]))
    print("First chunk page:", results[0]["page"])
