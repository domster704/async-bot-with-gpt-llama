from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.application.services.chat import ChatService
from src.domain.entities.message import Message as MessageEntity
from src.presentation.bot.middleware.di_middleware import DependencyInjectionChatService
from src.presentation.bot.middleware.exceptions import (
    DependencyInjectionChatServiceNoFoundError,
)
from src.presentation.bot.states.chat_ import ChatStates
from src.presentation.bot.utils.get_chat_service import get_chat_service

chat_router = Router()


@chat_router.message(ChatStates.waiting_for_story_intro)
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


@chat_router.message(ChatStates.chatting, F.text & ~F.text.startswith("/"))
async def chat_handler(
    message: Message,
    state: FSMContext,
    chat_service: DependencyInjectionChatService,
) -> None:
    """Обрабатывает пользовательские сообщения в состоянии активного общения с LLM.

    Получает текущее состояние диалога, извлекает выбранную модель,
    добавляет новое сообщение в историю и запрашивает ответ от языковой модели

    Notes:
        Если сообщение пользователя пустое или слишком длинное (см. TextValueObject),
        модель не будет вызвана, и пользователь получит уведомление об ошибке.
    """
    try:
        service: ChatService = await get_chat_service(state, chat_service)
    except (DependencyInjectionChatServiceNoFoundError, ValueError) as e:
        await message.answer(
            "Не удалось найти модель для генерации истории. Попробуйте выбрать заново с /start."
        )
        return None

    data = await state.get_data()
    messages: list[MessageEntity] = data.get("messages", [])

    reply = await service.handle_user_message(messages, message.text)

    if reply is not None:
        await state.update_data(messages=messages)
        await message.answer(reply)
        await message.answer("❓Какое следующее действие?")
    elif reply is None:
        await message.answer(
            "Ошибка во время обработки запроса. Возможно, ваш запрос пустой или слишком длинный."
        )

    return None
