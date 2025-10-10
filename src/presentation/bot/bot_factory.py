from aiogram import Bot, Dispatcher

from src.infrastructure.config.settings import Settings
from src.presentation.bot.handlers.chat import chat_router
from src.presentation.bot.handlers.start import start_router
from src.presentation.bot.middleware.di_middleware import DependencyInjectionMiddleware, DependencyInjection
from src.presentation.bot.middleware.error_handler_middleware import ErrorHandlerMiddleware


def create_bot_and_dispatcher(helpers: DependencyInjection, settings: Settings) -> tuple[Bot, Dispatcher]:
    bot = Bot(token=settings.bot_token)
    dp = Dispatcher()

    dp.message.middleware(DependencyInjectionMiddleware(helpers))
    dp.message.middleware(ErrorHandlerMiddleware())

    dp.include_router(start_router)
    dp.include_router(chat_router)

    return bot, dp
