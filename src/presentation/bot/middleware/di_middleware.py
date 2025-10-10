from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Awaitable, Any, TypedDict

from aiogram import BaseMiddleware
from aiogram.types import Message

from src.application.services.chat import ChatService
from src.domain.entities.model_type import ModelType
from src.presentation.bot.middleware.exceptions import (
    DependencyInjectionChatServiceNoFoundError,
)


class ChatMiddlewareData(TypedDict, total=False):
    """Типизированное описание данных middleware

    Атрибуты:
        chat_service (DependencyInjectionChatService): Контейнер зависимостей для ChatService
    """

    chat_service: DependencyInjectionChatService


@dataclass
class DependencyInjectionChatService:
    """Контейнер зависимостей для ChatService.

    Хранит соответствие между типом модели (ModelType)
    и экземпляром ChatService, предоставляя удобный доступ
    к нужному сервису по типу модели

    Attributes:
        services (dict[ModelType, ChatService]): Словарь, где ключ — тип модели, значение — сервис
    """

    services: dict[ModelType, ChatService]

    def get(self, model: ModelType) -> ChatService:
        """Возвращает экземпляр ChatService по типу модели

        Args:
            model (ModelType): Тип модели (например, ModelType.LLaMA или ModelType.Qwen)

        Returns:
            ChatService: Экземпляр сервиса, связанный с указанной моделью

        Raises:
            ValueError: Если для переданного типа модели не найден зарегистрированный сервис
        """
        if model not in self.services:
            raise DependencyInjectionChatServiceNoFoundError(
                f"Ни один ChatService не зарегистрирован для модели: {model}"
            )
        return self.services[model]


class DependencyInjectionMiddleware(BaseMiddleware):
    """Middleware для внедрения зависимостей (DI) в aiogram-хендлеры.

    https://docs.aiogram.dev/en/latest/dispatcher/dependency_injection.html#using-type-hints

    Добавляет в контекст data объект chat_service, предоставляющий
    доступ к контейнеру DependencyInjectionChatService. Это позволяет
    хендлерам динамически выбирать нужный ChatService в зависимости от модели

    Attributes:
        _helpers (DependencyInjectionChatService): Контейнер с зарегистрированными сервисами
    """

    def __init__(self, helpers: DependencyInjectionChatService):
        """Инициализирует middleware с контейнером зависимостей

        Args:
            helpers (DependencyInjectionChatService): Контейнер, содержащий экземпляры ChatService
        """
        self._helpers = helpers

    async def __call__(
        self,
        handler: Callable[[Message, dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: ChatMiddlewareData,
    ) -> Any:
        """Передаёт объект зависимостей в контекст обработчика сообщений

        Args:
            handler (Callable): Функция-обработчик события
            event (Message): Сообщение Telegram, вызвавшее событие
            data (dict[str, Any]): Контекст данных, передаваемый в хендлер

        Returns:
            Any: Результат выполнения хендлера
        """
        data["chat_service"] = self._helpers
        return await handler(event, data)
