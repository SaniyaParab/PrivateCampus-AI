
import numpy as np
from embeddings import generate_embedding


def cosine_similarity(a, b):
    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        return 0.0

    return float(np.dot(a, b) / denominator)


def retrieve_chunks(question, embedded_chunks, top_k=3):
    question_vector = generate_embedding(question)

    scored_chunks = []

    for chunk in embedded_chunks:
        score = cosine_similarity(
            question_vector,
            chunk["embedding"]
        )

        scored_chunks.append({
            "text": chunk["text"],
            "page": chunk["page"],
            "score": score
        })

    scored_chunks.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return [
    chunk for chunk in scored_chunks[:top_k]
    if chunk["score"] >= 0.30
]
