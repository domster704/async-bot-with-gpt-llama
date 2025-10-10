import asyncio

from src.application.services.chat import ChatService
from src.infrastructure.config.settings import settings
from src.infrastructure.llm.lamma import LLaMAGateway
from src.infrastructure.llm.qwen import QwenGateway
from src.presentation.bot.bot_factory import create_bot_and_dispatcher
from src.presentation.bot.middleware.di_middleware import DependencyInjection


async def main():
    llama = LLaMAGateway(settings.llama_model_url)
    chat_service_llama = ChatService(llama)

    qwen = QwenGateway(settings.llama_model_url)
    chat_service_qwen = ChatService(qwen)

    helpers = DependencyInjection(
        chat_service_llama=chat_service_llama,
        chat_service_qwen=chat_service_qwen
    )

    bot, dp = create_bot_and_dispatcher(helpers, settings)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
