from dataclasses import dataclass
from typing import Callable, Awaitable, Any

from aiogram import BaseMiddleware
from aiogram.types import Message
from src.application.services.chat import ChatService


@dataclass
class Helpers:
    chat_service: ChatService


class HelpersMiddleware(BaseMiddleware):
    def __init__(self, helpers: Helpers):
        self._helpers = helpers

    async def __call__(
            self,
            handler: Callable[[Message, dict[str, Any]], Awaitable[Any]],
            event: Message,
            data: dict[str, Any]
    ) -> Any:
        data["chat_service"] = self._helpers.chat_service
        return await handler(event, data)
