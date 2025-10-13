from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.presentation.bot.keyboards.model_choice_keyboard import model_choice_keyboard

start_router = Router()


@start_router.message(Command("start"))
async def start_story(message: Message, state: FSMContext):
    """Обрабатывает команду /start и предлагает пользователю выбрать модель"""
    await message.answer(
        "Привет, это бот, который создает легенды! Выберете модель для генерации истории",
        reply_markup=model_choice_keyboard(),
    )
