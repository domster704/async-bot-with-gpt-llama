from aiogram import Bot, Dispatcher

from src.infrastructure.config.settings import Settings
from src.infrastructure.di.helpers_middleware import HelpersMiddleware, Helpers
from src.presentation.bot.handlers.chat_handler import router as chat_router
from src.presentation.bot.middleware.error_handler_middleware import ErrorHandlerMiddleware


def create_bot_and_dispatcher(helpers: Helpers, settings: Settings) -> tuple[Bot, Dispatcher]:
    bot = Bot(token=settings.bot_token)
    dp = Dispatcher()

    dp.message.middleware(HelpersMiddleware(helpers))
    dp.message.middleware(ErrorHandlerMiddleware())

    dp.include_router(chat_router)

    return bot, dp
