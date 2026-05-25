from datasets import load_dataset
import os

DATASET_NAME = "bitext/Bitext-customer-support-llm-chatbot-training-dataset"

os.makedirs("data, exist_ok=True")

print("Loading Datasets....")

dataset = load_dataset(DATASET_NAME, split="train")

df = dataset.to_pandas()

print("Dataset laoded successfully")
print("Rows:", len(df))
print("Columns:", df.columns.tolist())
print(df.head())

df.to_csv("data/customer_support.csv", index=False)

print("Saved to data/customer_support.csv")