from datetime import datetime

from pydantic import BaseModel, field_validator


class MessageResponseDTO(BaseModel):
    id: int
    chat_id: int
    text: str
    created_at: datetime


class MessageCreateDTO(BaseModel):
    chat_id: int
    text: str

    @field_validator("text")
    @classmethod
    def validate_text(cls, text: str) -> str:
        if text == "":
            raise ValueError("Message text cannot be empty")
        if len(text) > 5000:
            raise ValueError("Message text must not exceed 5000 characters")
        return text
