from fastapi import FastAPI
from app.api import router as chat_router

app = FastAPI(title="AI Chatbot API", version="1.0.0")
@app.get("/")
async def root():
    return {"message": "Welcome to the AI Chatbot API!"}

app.include_router(chat_router.router)