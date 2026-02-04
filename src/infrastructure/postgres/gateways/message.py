from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.application.errors.message import MessageNotFoundException
from src.application.schemas.message import MessageCreateDTO, MessageResponseDTO
from src.infrastructure.postgres.models.message import Message


class MessageDBGateway:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_current_message(self, message_id: int) -> MessageResponseDTO:
        result = await self.session.execute(select(Message).where(Message.id == message_id))
        message: Message = result.scalars().first()
        if message is None:
            raise MessageNotFoundException()
        return MessageResponseDTO(**message.as_dict())

    async def create_message(self, message_data: MessageCreateDTO) -> MessageResponseDTO:
        new_message = Message(chat_id=message_data.chat_id, text=message_data.text)
        self.session.add(new_message)
        await self.session.commit()
        await self.session.refresh(new_message)
        return await self.get_current_message(new_message.id)

    async def get_messages_by_chat(self, chat_id: int, limit: int = 20) -> List[MessageResponseDTO]:
        stmt = (
            select(Message)
            .where(Message.chat_id == chat_id)
            .order_by(Message.created_at.desc())
            .limit(limit)
        )
        result = await self.session.execute(stmt)
        messages = result.scalars().all()

        return [MessageResponseDTO(**msg.as_dict()) for msg in messages]
