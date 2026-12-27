
import csv
import time
import os
import sys
import psutil

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from assistant import build_knowledge_base, ask_question

INPUT_FILE = "evaluation/evaluation_questions.csv"
OUTPUT_FILE = "evaluation/evaluation_results.csv"

print("Loading PrivateCampus AI...")
knowledge_base = build_knowledge_base()

process = psutil.Process(os.getpid())
results = []

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    questions = list(csv.DictReader(file))

for item in questions:
    question = item["Question"]

    print("\nTesting:", item["Question_ID"], question)

    memory_before = process.memory_info().rss / (1024 * 1024)
    start = time.perf_counter()

    answer, sources = ask_question(question, knowledge_base)

    response_time = time.perf_counter() - start
    memory_after = process.memory_info().rss / (1024 * 1024)

    item["Actual_Answer"] = answer
    item["Response_Time"] = round(response_time, 2)
    item["Memory_MB"] = round(memory_after, 2)
    item["Source_Pages"] = ", ".join(
        str(source["page"]) for source in sources
    )

    results.append(item)

    print("Answer:", answer)
    print("Response time:", round(response_time, 2), "seconds")

fieldnames = list(results[0].keys())

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print("\nEvaluation completed!")
print("Results saved to:", OUTPUT_FILE)

