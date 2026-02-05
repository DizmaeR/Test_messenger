from fastapi import APIRouter, Depends
from src.application.errors.chat import ChatNotFoundException
from src.application.schemas.chat import (
    ChatCreateDTO,
    ChatResponseDTO,
    ChatWithMessagesResponseDTO,
)
from src.application.schemas.message import MessageCreateDTO, MessageResponseDTO
from src.presentation.fastapi.dependencies import get_chat_service, get_message_service
from src.presentation.schemas import StatusSchema
from src.services.chat.service import ChatService
from src.services.message.service import MessageService

ROUTER = APIRouter(prefix="/chats")


@ROUTER.post("/", response_model=ChatResponseDTO, summary="Создать чат")
async def create_chat(
    chat_data: ChatCreateDTO, chat_service: ChatService = Depends(get_chat_service)
) -> ChatResponseDTO:
    return await chat_service.create_chat(chat_data)


@ROUTER.post(
    "/{id}/messages",
    response_model=MessageResponseDTO,
    summary="Создать сообщение в чате",
)
async def create_message(
    message_data: MessageCreateDTO,
    message_service: MessageService = Depends(get_message_service),
) -> MessageResponseDTO:
    return await message_service.create_message(message_data=message_data)


@ROUTER.get(
    "/{chat_id}",
    responses={404: {"description": str(ChatNotFoundException())}},
    response_model=ChatWithMessagesResponseDTO,
    summary="получить чат и последние limit сообщений",
)
async def get_chat_with_messages(
    chat_id: int,
    limit: int = 20,
    chat_service: ChatService = Depends(get_chat_service),
) -> ChatWithMessagesResponseDTO:
    return await chat_service.get_chat_with_message(chat_id, limit)


@ROUTER.delete("/{chat_id}", response_model=StatusSchema, summary="Удалить чат")
async def delete_chat(
    chat_id: int,
    chat_service: ChatService = Depends(get_chat_service),
) -> StatusSchema:
    await chat_service.delete_chat(chat_id)
    return StatusSchema(status="Chat successful deleted")
