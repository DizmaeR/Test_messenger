from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String
from src.infrastructure.postgres.connection import Base


class Message(Base):
    __tablename__ = "Messages"
    id = Column(Integer, primary_key=True)
    chat_id = Column(Integer, nullable=False)
    text = Column(String(5000), nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)
