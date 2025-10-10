from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from src.domain.entities.model_type import ModelType
from src.presentation.bot.callbacks.model_callback import ModelChoiceCallback


def model_choice_keyboard() -> InlineKeyboardMarkup:
    """Создаёт inline-клавиатуру для выбора языковой модели.

    Каждая кнопка содержит callback с информацией о выбранной модели.
    CallbackData сериализуется через ModelChoiceCallback

    Returns:
        InlineKeyboardMarkup: Объект клавиатуры с вариантами выбора модели
    """
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Llama-3.2-1B-Instruct",
                    callback_data=ModelChoiceCallback(
                        name=ModelType.LLaMA, description="Llama-3.2-1B-Instruct"
                    ).pack(),
                ),
            ],
            [
                InlineKeyboardButton(
                    text="Qwen2.5-1.5B-Instruct",
                    callback_data=ModelChoiceCallback(
                        name=ModelType.Qwen, description="Qwen2.5-1.5B-Instruct"
                    ).pack(),
                ),
            ],
        ]
    )
