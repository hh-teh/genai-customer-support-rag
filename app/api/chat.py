from fastapi import APIRouter, HTTPException

from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.services.rag_service import RAGService
from app.services.llm_service import LLMService


router = APIRouter()

rag_service = RAGService()
llm_service = LLMService()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    try:
        sources = rag_service.retrieve(request.message)

        if not sources:
            raise HTTPException(
                status_code=404,
                detail="No relevant support knowledge found."
            )

        answer = llm_service.generate_answer(
            question=request.message,
            context=sources
        )

        return ChatResponse(
            answer=answer,
            sources=sources
        )

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(error)}"
        )