# BaseModel (FastAPI) to validate data
# List used to define list types, List [Source]
from pydantic import BaseModel
from typing import List


# user --> API
class ChatRequest(BaseModel):
    message: str

# Retrieved Source : From ChromaDB after semantic search
class Source(BaseModel):
    question: str
    answer: str
    intent: str
    category: str

# API --> Frontend 
# answer = LLM Generated answer , sources = RAG context
class ChatResponse(BaseModel):
    answer: str
    sources: List[Source]

    