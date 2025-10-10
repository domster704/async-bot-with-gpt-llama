import traceback
from typing import Callable, Awaitable, Any

from aiogram import BaseMiddleware
from aiogram.types import Update


class ErrorHandlerMiddleware(BaseMiddleware):
    async def __call__(
            self,
            handler: Callable[[Update, dict[str, Any]], Awaitable[Any]],
            event: Update,
            data: dict[str, Any]
    ) -> Any:
        try:
            return await handler(event, data)
        except Exception as e:
            print(f"Ошибка при обработке {event}: {e}")
            print(traceback.format_exc())
            if hasattr(event, "message"):
                await event.message.answer("Произошла ошибка. Попробуй позже.")
