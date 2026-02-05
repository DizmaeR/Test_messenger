from datetime import datetime
from typing import List

from pydantic import BaseModel, field_validator
from src.application.schemas.message import MessageResponseDTO


class ChatCreateDTO(BaseModel):
    title: str

    @field_validator("title")
    @classmethod
    def strip_and_validate_title(cls, title: str) -> str:
        stripped_title = title.strip()
        if 0 < len(stripped_title) < 201:
            return stripped_title
        raise ValueError(
            "Title cannot be empty, contain only space and must not exceed 200 characters"
        )


class ChatResponseDTO(BaseModel):
    id: int
    title: str
    created_at: datetime


class ChatWithMessagesResponseDTO(BaseModel):
    chat: ChatResponseDTO
    messages: List[MessageResponseDTO]
