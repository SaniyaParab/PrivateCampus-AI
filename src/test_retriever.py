
from document_loader import load_document
from chunker import create_chunks
from embeddings import embed_chunks
from retriever import retrieve_chunks

pages = load_document("data/python_syllabus.pdf")

chunks = create_chunks(pages)

embedded_chunks = embed_chunks(chunks)

question = "What is the purpose of the Python programming course?"

results = retrieve_chunks(question, embedded_chunks)

print("\nQUESTION:", question)

for result in results:
    print("\nPage:", result["page"])
    print("Similarity:", round(result["score"], 4))
    print("Passage:", result["text"][:300])
