from src.domain.entities.message import Message, MessageRole


def test_message_creation():
    msg = Message(role=MessageRole.USER, content="123")
    assert msg.role == MessageRole.USER
    assert msg.content == "123"
