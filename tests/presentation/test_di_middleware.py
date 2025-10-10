from datetime import datetime

import pytest
from aiogram.types import Message, Chat

from src.application.services.chat import ChatService
from src.domain.entities.model_type import ModelType
from src.domain.interfaces.llm import LLMGateway
from src.presentation.bot.middleware.di_middleware import (
    DependencyInjectionMiddleware,
    DependencyInjectionChatService, ChatMiddlewareData,
)


class DummyLLM(LLMGateway):
    async def chat(self, messages): return "ok"


@pytest.mark.asyncio
async def test_dependency_injection_middleware_injects_service():
    helpers = DependencyInjectionChatService(
        services={
            ModelType.LLaMA: ChatService(DummyLLM())
        }
    )
    middleware = DependencyInjectionMiddleware(helpers)

    async def handler(event, data: ChatMiddlewareData):
        assert "chat_service" in data
        assert data["chat_service"].services is not None
        assert data["chat_service"].services[ModelType.LLaMA] is not None
        assert isinstance(data["chat_service"].services[ModelType.LLaMA], ChatService)
        return "123"

    msg = Message(
        message_id=1,
        date=datetime.now(),
        chat=Chat(
            id=1,
            type="private",
        ),
        text="hi"
    )
    result = await middleware(handler, msg, {})
    assert result == "123"
