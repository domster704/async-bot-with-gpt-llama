from dataclasses import dataclass
from typing import Callable, Awaitable, Any

from aiogram import BaseMiddleware
from aiogram.types import Message

from src.application.services.chat import ChatService


@dataclass
class DependencyInjection:
    chat_service_llama: ChatService
    chat_service_qwen: ChatService


class DependencyInjectionMiddleware(BaseMiddleware):
    def __init__(self, helpers: DependencyInjection):
        self._helpers = helpers

    async def __call__(
            self,
            handler: Callable[[Message, dict[str, Any]], Awaitable[Any]],
            event: Message,
            data: dict[str, Any]
    ) -> Any:
        data["chat_service_llama"] = self._helpers.chat_service_llama
        data["chat_service_qwen"] = self._helpers.chat_service_qwen
        return await handler(event, data)
