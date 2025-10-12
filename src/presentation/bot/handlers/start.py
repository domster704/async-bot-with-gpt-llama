from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.application.services.chat import ChatService
from src.domain.entities.message import Message as MessageEntity
from src.presentation.bot.keyboards.model_choice_keyboard import model_choice_keyboard
from src.presentation.bot.middleware.di_middleware import DependencyInjectionChatService
from src.presentation.bot.middleware.exceptions import (
    DependencyInjectionChatServiceNoFoundError,
)
from src.presentation.bot.states.chat_ import ChatStates
from src.presentation.bot.utils.get_chat_service import get_chat_service

start_router = Router()


@start_router.message(Command("start"))
async def start_story(message: Message, state: FSMContext):
    """Обрабатывает команду /start и предлагает пользователю выбрать модель"""
    await message.answer(
        "Привет, это бот, который создает легенды! Выберете модель для генерации истории",
        reply_markup=model_choice_keyboard(),
    )


@start_router.message(ChatStates.waiting_for_story_intro)
async def handle_story_intro(
    message: Message, state: FSMContext, chat_service: DependencyInjectionChatService
) -> None:
    """Обрабатывает ввод предыстории легенды пользователем.

    На этом этапе бот:
        1. Получает выбранную пользователем модель.
        2. Создаёт начальные сообщения с системным промптом и вступлением.
        3. Сохраняет историю сообщений в состоянии FSM.
        4. Переводит пользователя в режим общения с моделью.
    """
    try:
        service: ChatService = await get_chat_service(state, chat_service)
    except (DependencyInjectionChatServiceNoFoundError, ValueError) as e:
        await message.answer(
            "Не удалось найти модель для генерации истории. Попробуйте выбрать заново с /start."
        )
        return None

    story_intro = message.text
    history: list[MessageEntity] = await service.start_story(story_intro)

    await state.update_data(messages=history)
    await state.set_state(ChatStates.chatting)

    await message.answer("⭐️ История началась... Какое ваше первое действие?")
    return None
