from src.application.schemas.chat import (
    ChatCreateDTO,
    ChatResponseDTO,
    ChatWithMessagesResponseDTO,
)
from src.infrastructure.postgres.gateways.chat import ChatDBGateway
from src.infrastructure.postgres.gateways.message import MessageDBGateway


class ChatService:
    def __init__(self, chat_gateway: ChatDBGateway, message_gateway: MessageDBGateway):
        self.chat_gateway = chat_gateway
        self.message_gateway = message_gateway

    async def create_chat(self, chat_data: ChatCreateDTO) -> ChatResponseDTO:
        return await self.chat_gateway.create_chat(chat_data)

    async def get_chat_with_message(
        self, chat_id: int, limit: int = 20
    ) -> ChatWithMessagesResponseDTO:
        chat = await self.chat_gateway.get_current_chat(chat_id)
        messages = await self.message_gateway.get_messages_by_chat(chat_id, limit)
        return ChatWithMessagesResponseDTO(chat=chat, messages=messages)

    async def delete_chat(self, chat_id: int):
        await self.chat_gateway.delete_chat(chat_id)
