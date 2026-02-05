from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.infrastructure.postgres.connection import get_db_session
from src.infrastructure.postgres.gateways.chat import ChatDBGateway
from src.infrastructure.postgres.gateways.message import MessageDBGateway
from src.services.chat.service import ChatService
from src.services.message.service import MessageService


def get_chat_service(db_session: AsyncSession = Depends(get_db_session)) -> ChatService:
    chat_gateway = ChatDBGateway(session=db_session)
    message_gateway = MessageDBGateway(session=db_session)
    return ChatService(chat_gateway=chat_gateway, message_gateway=message_gateway)


def get_message_service(
    db_session: AsyncSession = Depends(get_db_session),
) -> MessageService:
    message_gateway = MessageDBGateway(session=db_session)
    chat_gateway = ChatDBGateway(session=db_session)
    return MessageService(message_gateway=message_gateway, chat_gateway=chat_gateway)
