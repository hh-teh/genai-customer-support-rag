# VectorDB --> chromaDB 
# SentenceTransformer : text --> embeddings (LLM)
import chromadb
from sentence_transformers import SentenceTransformer

# ChromaDB vector database stored 
# ChromaDB collection that stores support knowledge
VECTOR_DB_PATH = "vector_store"
COLLECTION_NAME = "support_knowledge"

# RAGService: 
# 1. Take User question
# 2. Convert Question --> Embeddings
# 3. Search ChromaDB
# 4. Return relevant support sources
class RAGService:

    def __init__(self):
        print("Loading embedding model...")

        self.embedding_model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        print("Connecting to vector database...")

        self.client = chromadb.PersistentClient(
            path=VECTOR_DB_PATH
        )

        self.collection = self.client.get_collection(
            name=COLLECTION_NAME
        )

    def retrieve(self, question: str, top_k: int = 3):
        question_embedding = self.embedding_model.encode(
            question
        ).tolist()

        results = self.collection.query(
            query_embeddings=[question_embedding],
            n_results=top_k
        )

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]

        structured_sources = []

        for document, metadata in zip(documents, metadatas):
            source = {
                "question": self.extract_section(
                    document,
                    "Customer question:",
                    "Support answer:"
                ),
                "answer": self.extract_section(
                    document,
                    "Support answer:",
                    "Intent:"
                ),
                "intent": metadata.get("intent", ""),
                "category": metadata.get("category", "")
            }

            structured_sources.append(source)

        return structured_sources

    def extract_section(self, text: str, start_marker: str, end_marker: str):
        start_index = text.find(start_marker)
        end_index = text.find(end_marker)

        if start_index == -1:
            return ""

        start_index = start_index + len(start_marker)

        if end_index == -1:
            return text[start_index:].strip()

        return text[start_index:end_index].strip()