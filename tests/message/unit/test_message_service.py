from datetime import datetime
from unittest.mock import AsyncMock

import pytest
from fastapi import HTTPException
from src.application.schemas.message import MessageCreateDTO, MessageResponseDTO
from src.services.message.service import MessageService


@pytest.fixture
def chat_gateway_mock():
    return AsyncMock()


@pytest.fixture
def message_gateway_mock():
    return AsyncMock()


@pytest.fixture
def message_service(chat_gateway_mock, message_gateway_mock):
    return MessageService(message_gateway=message_gateway_mock, chat_gateway=chat_gateway_mock)


@pytest.fixture
def sample_message_response():
    return MessageResponseDTO(
        id=1, chat_id=123, text="Hello", created_at=datetime(2026, 2, 5, 10, 0, 0)
    )


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "chat_exists, should_fail, expected_error",
    [(False, True, HTTPException), (True, False, None)],
)
async def test_create_message(
    chat_exists: bool,
    should_fail: bool,
    expected_error,
    message_service,
    chat_gateway_mock,
    message_gateway_mock,
    sample_message_response,
):
    message_data = MessageCreateDTO(chat_id=123, text="Hello")
    chat_gateway_mock.exists.return_value = chat_exists
    if chat_exists:
        message_gateway_mock.create_message.return_value = sample_message_response

    if should_fail:
        with pytest.raises(HTTPException) as exc_info:
            await message_service.create_message(message_data)
        assert exc_info.value.status_code == 404
        assert exc_info.value.detail == "Chat not found"
        message_gateway_mock.create_message.assert_not_called()
    else:
        result = await message_service.create_message(message_data)
        assert result == sample_message_response
        chat_gateway_mock.exists.assert_awaited_once_with(123)
        message_gateway_mock.create_message.assert_awaited_once_with(message_data)
