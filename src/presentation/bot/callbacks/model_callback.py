from aiogram.filters.callback_data import CallbackData

from src.domain.entities.model_type import ModelType


class ModelChoiceCallback(CallbackData, prefix="model"):
    """CallbackData для обработки выбора языковой модели пользователем.

    Используется для передачи данных при нажатии на кнопки выбора модели
    (например, LLaMA или Qwen) в интерфейсе Telegram-бота

    Атрибуты:
        name (ModelType): Имя выбранной модели из перечисления ModelType
        description (str): Полное имя выбранной модели
    """

    name: ModelType
    description: str
