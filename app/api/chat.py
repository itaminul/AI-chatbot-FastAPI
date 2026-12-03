from fastapi import APIRouter, Depends
from app.services.chat_service import chat_service
from app.schemas.chat import ChatRequest, ChatResponse

router = APIRouter()


from pydantic import BaseModel, Field


class ChatRequest(BaseModel):

    message: str = Field(
        min_length=1,
        max_length=4000
    )


class ChatResponse(BaseModel):

    response: str = Field(..., description="Markdown-formatted response from the AI model")
    model: str
