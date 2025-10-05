from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def model_choice_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="LLaMA 2 7B", callback_data="model_llama2"),
            InlineKeyboardButton(text="RuGPT-3 Medium", callback_data="model_rugpt3"),
        ],
        [
            InlineKeyboardButton(text="Назад", callback_data="back_to_menu")
        ]
    ])
