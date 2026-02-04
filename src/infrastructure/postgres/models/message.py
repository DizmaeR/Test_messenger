from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from src.infrastructure.postgres.connection import Base


class Message(Base):
    __tablename__ = "Messages"
    id = Column(Integer, primary_key=True)
    chat_id = Column(Integer, ForeignKey("chats.id", ondelete="CASCADE"), nullable=False)
    text = Column(String(5000), nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)

    chat = relationship("Chat", back_populates="messages")
