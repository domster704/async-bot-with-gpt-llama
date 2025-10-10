from dataclasses import dataclass
from enum import StrEnum


class MessageRole(StrEnum):
    """Перечисление ролей сообщений в диалоге.

    Attributes:
        SYSTEM (str): Роль системного сообщения — задаёт поведение модели
        USER (str): Роль пользователя — текст, введённый человеком
        ASSISTANT (str): Роль ассистента — ответ языковой модели
    """

    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"


@dataclass
class Message:
    """Класс для представления одного сообщения в диалоге.

    Attributes:
        role (MessageRole): Роль автора сообщения (system, user, assistant)
        content (str): Текстовое содержимое сообщения
    """

    role: MessageRole
    content: str
