from dataclasses import dataclass

from src.application.services.chat import ChatService
from src.infrastructure.config.settings import settings
from src.infrastructure.llm.huggingface_gateway import HuggingFaceGateway


@dataclass
class Container:
    chat_service: ChatService


def create_container() -> Container:
    llm = HuggingFaceGateway(
        hf_token=settings.hf_token,
        model_name=settings.llm_model_1
    )
    chat_service = ChatService(llm_gateway=llm)
    return Container(chat_service=chat_service)
