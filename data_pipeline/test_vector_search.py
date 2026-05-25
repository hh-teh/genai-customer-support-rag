import chromadb
from sentence_transformers import SentenceTransformer

VECTOR_DB_PATH = "vector_store"
COLLECTION_NAME = "support_knowledge"

print("Loading embedding model...")
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

print("Connecting to vector database...")
client = chromadb.PersistentClient(path=VECTOR_DB_PATH)

collection = client.get_collection(
    name=COLLECTION_NAME
)

question = "How can I cancel my order?"

question_embedding = embedding_model.encode(question).tolist()

results = collection.query(
    query_embeddings=[question_embedding],
    n_results=3
)

print("\nUser question:")
print(question)

print("\nTop search results:")

for i, document in enumerate(results["documents"][0], start=1):
    print(f"\n--- Result {i} ---")
    print(document[:1000])