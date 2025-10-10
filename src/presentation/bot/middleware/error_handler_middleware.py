import traceback
from typing import Callable, Awaitable, Any

from aiogram import BaseMiddleware
from aiogram.types import Update


class ErrorHandlerMiddleware(BaseMiddleware):
    """Middleware для обработки исключений во время работы бота.

    Этот middleware служит для безопасного перехвата и логирования ошибок,
    возникающих при выполнении хендлеров aiogram. Если у события есть аттрибут "message",
    пользователю отправляется уведомление о сбое

    Examples:
        dp.message.middleware(ErrorHandlerMiddleware())
    """

    async def __call__(
        self,
        handler: Callable[[Update, dict[str, Any]], Awaitable[Any]],
        event: Update,
        data: dict[str, Any],
    ) -> Any:
        """Перехватывает ошибки, возникающие при обработке событий Telegram

        Args:
            handler (Callable): Функция-обработчик события
            event (Update): Объект обновления Telegram (сообщение, callback и т.д.)
            data (dict[str, Any]): Контекст данных, передаваемый в хендлер

        Returns:
            Any: Результат выполнения обработчика события, если ошибок не возникло

        Exception:
            Выводит трассировку ошибки в консоль и отправляет пользователю сообщение
            "Произошла ошибка. Попробуй позже." при наличии поля "message" в объекте события
        """
        try:
            return await handler(event, data)
        except Exception as e:
            print(f"Ошибка при обработке {event}: {e}")
            print(traceback.format_exc())
            if hasattr(event, "message"):
                await event.message.answer("Произошла ошибка. Попробуй позже.")
