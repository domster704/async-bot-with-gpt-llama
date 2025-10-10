from typing import Protocol

from src.domain.entities.message import Message


class LLMGateway(Protocol):
    """Протокол интерфейса для шлюзов взаимодействия с языковыми моделями.

    Определяет контракт, который должны реализовывать конкретные классы-шлюзы
    (например, LLaMAGateway, QwenGateway), чтобы обеспечивать единый способ общения
    с моделью через метод LLMGateway.chat
    """

    async def chat(self, messages: list[Message]) -> str:
        """Отправляет список сообщений в модель и получает ответ.

        Args:
            messages (list[Message]): История сообщений, включая system, user и assistant роли.

        Returns:
            str: Ответ, сгенерированный языковой моделью.
        """
        ...
