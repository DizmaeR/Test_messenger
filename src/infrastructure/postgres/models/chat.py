from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String
from src.infrastructure.postgres.connection import Base


class Chat(Base):
    __tablename__ = "chats"
    id = Column(Integer, primary_key=True)
    title = Column(String(1200), nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)
