
import ollama

from document_loader import load_document
from chunker import create_chunks
from embeddings import embed_chunks
from retriever import retrieve_chunks


LLM_MODEL = "qwen2.5:1.5b-instruct"
PDF_PATH = "data/python_syllabus.pdf"


def build_knowledge_base():
    print("Loading document...")

    pages = load_document(PDF_PATH)

    print("Creating chunks...")

    chunks = create_chunks(pages)

    print("Generating embeddings...")

    embedded_chunks = embed_chunks(chunks)

    print("Knowledge base ready!")

    return embedded_chunks



def ask_question(question, embedded_chunks):
    results = retrieve_chunks(
        question,
        embedded_chunks,
        top_k=3
    )

    # If no relevant passage is found, do not ask the LLM to guess.
    if not results:
        return (
            "I could not find this information in the document.",
            []
        )

    context = ""

    for result in results:
        context += (
            f"\n[PDF Page {result['page']}]\n"
            f"{result['text']}\n"
        )

    
    prompt = f"""
You are a precise university document question-answering assistant.

Your task is to answer questions using ONLY the information
provided in the document context.

STRICT RULES:
1. Use only facts explicitly stated in the document context.
2. Never use your general knowledge or information from the internet.
3. Do not make assumptions or add examples that are not in the document.
4. If the context does not contain enough information to answer,
   respond exactly:
   "I could not find this information in the document."
5. If only part of the answer is available, clearly state what
   the document confirms and what it does not specify.
6. Keep answers concise, accurate and easy to understand.
7. Include the PDF page number supporting your answer.
8. Do not invent page numbers, facts, names or figures.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""


    response = ollama.chat(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0}
    )

    return response["message"]["content"], results



if __name__ == "__main__":

    knowledge_base = build_knowledge_base()

    print("\nPrivateCampus AI is ready!")

    while True:

        question = input("\nAsk a question (type exit to quit): ")

        if question.lower() == "exit":
            break

        answer, sources = ask_question(
            question,
            knowledge_base
        )

        print("\nAI ANSWER:")
        print(answer)

        print("\nSOURCE PAGES:")

        for source in sources:
            print(
                f"Page {source['page']} "
                f"| Similarity: {source['score']:.4f}"
            )
