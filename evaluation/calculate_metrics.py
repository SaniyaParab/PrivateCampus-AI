
import pandas as pd

df = pd.read_csv("evaluation/evaluation_results.csv")

print("\n===== PRIVATECAMPUS AI EVALUATION =====")

print("Total questions:", len(df))

print("Average response time:",
      round(df["Response_Time"].mean(), 2), "seconds")

print("Average process memory:",
      round(df["Memory_MB"].mean(), 2), "MB")

print("\nResults file loaded successfully.")

