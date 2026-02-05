from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.application.errors.chat import ChatNotFoundException
from src.application.schemas.chat import ChatCreateDTO, ChatResponseDTO
from src.infrastructure.postgres.models.chat import Chat


class ChatDBGateway:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_current_chat(self, chat_id: int) -> ChatResponseDTO:
        result = await self.session.execute(select(Chat).where(Chat.id == chat_id))
        chat: Chat = result.scalars().first()
        if chat is None:
            raise ChatNotFoundException()
        return ChatResponseDTO(**chat.as_dict())

    async def create_chat(self, chat_data: ChatCreateDTO) -> ChatResponseDTO:
        new_chat = Chat(
            title=chat_data.title,
        )
        self.session.add(new_chat)
        await self.session.commit()
        await self.session.refresh(new_chat)
        return await self.get_current_chat(new_chat.id)

    async def delete_chat(self, chat_id: int):
        result = await self.session.execute(select(Chat).where(Chat.id == chat_id))
        chat = result.scalars().first()
        if chat:
            await self.session.delete(chat)
            await self.session.commit()
        else:
            raise ChatNotFoundException()

    async def exists(self, chat_id: int) -> bool:
        result = await self.session.execute(select(Chat.id).where(Chat.id == chat_id))
        return result.scalar() is not None
