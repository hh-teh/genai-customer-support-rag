from fastapi import FastAPI
#/api/chat file import router
from app.api.chat import router as chat_router

# FastAPI application object
app = FastAPI(
    title="GenAI Customer Support System"
)

# Register router from chat with FastAPI , /api/chat
app.include_router(
    chat_router,
    prefix="/api"
)

# Root endpoint , check backend is running 
@app.get("/")
def root():
    return {
        "message": "AI Support System Running"
    }