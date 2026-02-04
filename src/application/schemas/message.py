from datetime import datetime

from pydantic import BaseModel, Field


class MessageResponseDTO(BaseModel):
    id: int
    chat_id: int
    text: str = Field(..., min_length=1, max_length=5001)
    created_at: datetime


class MessageCreateDTO(BaseModel):
    chat_id: int
    text: str
