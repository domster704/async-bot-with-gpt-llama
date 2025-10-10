from src.application.prompts.system_prompts import BASE_SYSTEM_PROMPT
from src.domain.entities.message import Message, MessageRole
from src.domain.interfaces.llm import LLMGateway
from src.domain.value_object.user_input import UserInput, TextValueObject


class ChatService:
    """Сервис для взаимодействия с языковой моделью через LLMGateway.

    Класс управляет историей сообщений, формирует системный промпт
    и отправляет запросы к языковой модели для генерации ответов.

    Attributes:
        _llm (LLMGateway): Объект-шлюз для взаимодействия с конкретной LLM
        _history (list[Message]): История сообщений в текущем диалоге
    """

    def __init__(self, llm_gateway: LLMGateway):
        """Инициализирует сервис чата с переданным шлюзом LLM

        Args:
            llm_gateway (LLMGateway): Экземпляр класса, реализующего интерфейс LLMGateway
        """
        self._llm = llm_gateway
        self._history: list[Message] = []

    async def start_story(self, story_intro: str) -> list[Message]:
        """Создаёт начальную историю и системный промпт для легенды.

        Генерирует сообщение с системным промптом, объединённым с введённой
        пользователем предысторией, и добавляет начальное сообщение ассистента

        Args:
            story_intro (str): Предыстория, введённая пользователем

        Returns:
            list[Message]: Начальный список сообщений для диалога
        """
        system_prompt = f"{BASE_SYSTEM_PROMPT}\n\nBackstory: {story_intro.strip()}"
        return [
            Message(role=MessageRole.SYSTEM.value, content=system_prompt),
            Message(role=MessageRole.ASSISTANT.value, content="The story begins."),
        ]

    async def handle_user_message(
        self, history: list[Message], user_text: str
    ) -> str | None:
        """Обрабатывает сообщение пользователя и получает ответ от модели.

        Добавляет сообщение пользователя в историю, отправляет её в LLM,
        получает ответ и сохраняет его в историю. В случае ошибки
        (например, пустого ввода) возвращает None

        Args:
            history (list[Message]): Текущая история сообщений
            user_text (str): Текст, введённый пользователем

        Returns:
            str | None: Ответ модели или None, если произошла ошибка
        """
        try:
            user_input = UserInput(text=TextValueObject(value=user_text))

            history.append(
                Message(role=MessageRole.USER, content=user_input.text.value)
            )

            reply: str | None = await self._llm.chat(history)
            if reply is None:
                history.pop()
                return None

            history.append(Message(role=MessageRole.ASSISTANT, content=reply))

            return reply
        except ValueError as e:
            print("handle_user_message", e.__class__, e)
            return None
