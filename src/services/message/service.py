from src.application.errors.chat import ChatNotFoundException
from src.application.schemas.message import MessageCreateDTO, MessageResponseDTO
from src.infrastructure.postgres.gateways.chat import ChatDBGateway
from src.infrastructure.postgres.gateways.message import MessageDBGateway


class MessageService:
    def __init__(self, message_gateway: MessageDBGateway, chat_gateway: ChatDBGateway):
        self.message_gateway = message_gateway
        self.chat_gateway = chat_gateway

    async def create_message(self, message_data: MessageCreateDTO) -> MessageResponseDTO:
        if await self.chat_gateway.exists(message_data.chat_id):
            return await self.message_gateway.create_message(message_data)
        raise ChatNotFoundException()
