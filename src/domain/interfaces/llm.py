from typing import Protocol

from src.domain.entities.message import Message


class LLMGateway(Protocol):
    async def chat(self, messages: list[Message]) -> str:
        """

        Args:
            messages:

        Returns:
        """
        ...
