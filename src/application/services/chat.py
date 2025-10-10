from src.application.prompts.system_prompts import BASE_SYSTEM_PROMPT
from src.domain.entities.message import Message, MessageRole
from src.domain.interfaces.llm import LLMGateway
from src.domain.value_object.user_input import UserInput, TextValueObject


class ChatService:
    def __init__(self, llm_gateway: LLMGateway):
        self._llm = llm_gateway
        self._history: list[Message] = []

    async def start_story(self, story_intro: str) -> list[Message]:
        system_prompt = f"{BASE_SYSTEM_PROMPT}\n\nBackstory: {story_intro.strip()}"
        return [
            Message(role=MessageRole.SYSTEM.value, content=system_prompt),
            Message(role=MessageRole.ASSISTANT.value, content="The story begins.")
        ]

    async def handle_user_message(self, history: list[Message], user_text: str) -> str | None:
        try:
            user_input = UserInput(text=TextValueObject(value=user_text))

            history.append(Message(role=MessageRole.USER, content=user_input.text.value))

            reply: str | None = await self._llm.chat(history)
            if reply is None:
                history.pop()
                return None

            history.append(Message(role=MessageRole.ASSISTANT, content=reply))

            return reply
        except ValueError as e:
            print("handle_user_message", e.__class__, e)
            return None
