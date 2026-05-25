import pandas as pd
import chromadb
from sentence_transformers import SentenceTransformer
import os

DATA_PATH = "data/customer_support.csv"
VECTOR_DB_PATH = "vector_store"
COLLECTION_NAME = "support_knowledge"

print("Loading customer support dataset...")
df = pd.read_csv(DATA_PATH)

print("Loading embedding model...")
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

print("Creating vector database...")
os.makedirs(VECTOR_DB_PATH, exist_ok=True)

client = chromadb.PersistentClient(path=VECTOR_DB_PATH)

collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)

print("Adding data into vector database...")

for index, row in df.iterrows():
    text = f"""
Customer question:
{row["instruction"]}

Support answer:
{row["response"]}

Intent:
{row["intent"]}

Category:
{row["category"]}
"""

    embedding = embedding_model.encode(text).tolist()

    collection.add(
        ids=[str(index)],
        documents=[text],
        embeddings=[embedding],
        metadatas=[{
            "intent": str(row["intent"]),
            "category": str(row["category"])
        }]
    )

    if index % 1000 == 0:
        print(f"Added {index} records...")

print("Vector database created successfully.")
print("Total records:", collection.count())