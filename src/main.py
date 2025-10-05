import asyncio

from src.application.services.chat import ChatService
from src.infrastructure.config.settings import settings
from src.infrastructure.di.helpers_middleware import Helpers
from src.infrastructure.llm.huggingface_gateway import HuggingFaceGateway
from src.presentation.bot.bot_factory import create_bot_and_dispatcher


async def main():
    llm = HuggingFaceGateway(settings.hf_token, settings.llm_model)
    chat_service = ChatService(llm)
    helpers = Helpers(chat_service=chat_service)

    bot, dp = create_bot_and_dispatcher(helpers, settings)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
