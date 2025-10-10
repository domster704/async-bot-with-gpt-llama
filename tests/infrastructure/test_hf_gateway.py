import asyncio
from typing import override

import pytest
from huggingface_hub import InferenceTimeoutError
from requests import HTTPError

from src.domain.entities.message import Message, MessageRole
from src.infrastructure.llm.hf_base_gateway import BaseHuggingFaceGateway


@pytest.fixture
def gateway() -> BaseHuggingFaceGateway:
    return BaseHuggingFaceGateway(
        base_url="http://dummy",
        temperature=0.1,
        top_p=0.9,
        max_tokens=10,
    )


class DummyGateway(BaseHuggingFaceGateway):
    """Тестовый класс для имитации поведения API Hugging Face."""

    def __init__(self):
        super().__init__("dummy", temperature=0.1, top_p=0.9, max_tokens=10)
        self.called = 0

    @override
    def _perform_request(self, messages: list[Message]) -> str:
        self.called += 1
        return "Response OK"


def test_retry_call_success_first_try():
    gw = DummyGateway()
    result = gw._retry_call(lambda: gw._perform_request([]), max_retries=1)
    assert result == "Response OK"
    assert gw.called == 1


def test_retry_call_all_failures(monkeypatch):
    """Проверяет, что после всех неудачных попыток возвращается None."""
    from requests import HTTPError

    gw = DummyGateway()
    attempts = []

    def fail_func():
        attempts.append(1)
        raise HTTPError("Simulated fail")

    result = gw._retry_call(fail_func, max_retries=2)
    assert result is None
    assert len(attempts) == 3


def test_retry_call_eventually_succeeds():
    gw = DummyGateway()
    state = {"attempt": 0}

    def sometimes_fail():
        state["attempt"] += 1
        if state["attempt"] < 2:
            raise HTTPError("fail first")
        return "Success after retry"

    result = gw._retry_call(sometimes_fail, max_retries=3)
    assert result == "Success after retry"
    assert state["attempt"] == 2


def test_perform_request_success(monkeypatch, gateway: BaseHuggingFaceGateway):
    class DummyChatCompletionOutput:
        """Подменяем клиент Hugging Face"""

        class DummyChoiceChatCompletionOutput:
            class Msg:
                content = "Hello from model"

            message = Msg()

        choices = [DummyChoiceChatCompletionOutput()]

    def fake_chat_completion(messages, **kwargs):
        return DummyChatCompletionOutput()

    monkeypatch.setattr(gateway._client, "chat_completion", fake_chat_completion)

    msg = Message(role=MessageRole.USER, content="Hi")
    result = gateway._perform_request([msg])
    assert result == "Hello from model"


def test_perform_request_raises(monkeypatch, gateway: BaseHuggingFaceGateway):
    """Проверяет, что при ошибке API возбуждается исключение."""

    def raise_error(*args, **kwargs):
        raise HTTPError("Bad request")

    monkeypatch.setattr(gateway._client, "chat_completion", raise_error)

    msg = Message(role=MessageRole.USER, content="test")
    with pytest.raises(HTTPError):
        gateway._perform_request([msg])


@pytest.mark.asyncio
async def test_chat_runs_in_thread(monkeypatch):
    """Проверяет, что метод chat выполняется асинхронно и возвращает строку."""
    gw = DummyGateway()

    msg = Message(role=MessageRole.USER, content="Hi")
    result = await gw.chat([msg])
    assert result == "Response OK"


def test_retry_call_handles_timeout(monkeypatch):
    gw = DummyGateway()
    calls = []

    def fail_timeout():
        calls.append(1)
        raise InferenceTimeoutError("Timeout")

    result = gw._retry_call(fail_timeout, max_retries=2)
    assert result is None
    assert len(calls) == 3
