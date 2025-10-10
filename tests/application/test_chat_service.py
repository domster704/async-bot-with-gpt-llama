import pytest

from src.application.services.chat import ChatService
from src.domain.entities.message import MessageRole, Message
from src.domain.interfaces.llm import LLMGateway


class FakeLLM(LLMGateway):
    async def chat(self, messages: list[Message]) -> str:
        last_user_msg = [m for m in messages if m.role == MessageRole.USER][-1]
        return f"Echo: {last_user_msg.content}"


@pytest.mark.asyncio
async def test_start_story_creates_system_and_assistant_messages():
    service = ChatService(FakeLLM())
    story_intro = "A hero begins his journey"
    history = await service.start_story(story_intro)

    assert len(history) == 2
    assert history[0].role == MessageRole.SYSTEM
    assert "Backstory" in history[0].content
    assert history[1].role == MessageRole.ASSISTANT


@pytest.mark.asyncio
async def test_handle_user_message_returns_reply():
    service = ChatService(FakeLLM())
    history = []
    reply = await service.handle_user_message(history, "Hello world")

    assert reply == "Echo: Hello world"
    assert history[-1].role == MessageRole.ASSISTANT
    assert len(history) == 2


@pytest.mark.asyncio
async def test_handle_user_message_invalid_input():
    service = ChatService(FakeLLM())
    history = []
    result = await service.handle_user_message(history, "  ")
    assert result is None
