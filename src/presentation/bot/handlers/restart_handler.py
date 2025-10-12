from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.presentation.bot.keyboards.model_choice_keyboard import model_choice_keyboard

restart_router = Router()


@restart_router.message(Command("restart"))
async def restart_story(message: Message, state: FSMContext) -> None:
    """Перезапускает историю и очищает текущее состояние пользователя."""
    await state.clear()
    await message.answer(
        "🔄 История сброшена.\n\nВыбери модель, чтобы начать новую легенду:",
        reply_markup=model_choice_keyboard(),
    )
