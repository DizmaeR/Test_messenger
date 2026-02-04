from datetime import datetime

from pydantic import BaseModel, Field


class ChatCreateDTO(BaseModel):
    title: str = Field(..., min_length=1, max_length=201)


class ChatResponseDTO(BaseModel):
    id: int
    title: str
    created_at: datetime
